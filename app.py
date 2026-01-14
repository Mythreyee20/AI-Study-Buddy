import streamlit as st
import google.generativeai as genai

# PAGE SETUP
st.set_page_config(page_title="AI Study Buddy", page_icon="📘")
st.title("📘 AI Study Buddy")
st.write(
    "AI Study Buddy helps students learn quickly: explain topics, summarize notes, create quizzes, and generate flashcards."
)

# API KEY SETUP
genai.configure(api_key=st.secrets["GEMINI_API_KEY"]) 
model = genai.GenerativeModel("models/gemini-flash-latest")

# TABS FOR FEATURES
tab1, tab2, tab3, tab4 = st.tabs(
    ["Explain", "Summarize Notes", "Quiz", "Flashcards"]
)

# 1️⃣ Explain Topic
with tab1:
    topic = st.text_input("Enter a topic to explain:", key="explain")
    if st.button("Explain", key="explain_btn"):
        if topic.strip() == "":
            st.warning("Please enter a topic.")
        else:
            with st.spinner("AI is thinking..."):
                prompt = f"""
Explain the topic '{topic}' for a student.

Rules:
- Use very simple English
- Use bullet points
- Explain in detail (not short)
- Give at least 2 real-life examples
- End with a short summary
"""
                response = model.generate_content(prompt)
                st.subheader("📖 Explanation")
                st.write(response.text)

# 2️⃣ Summarize Notes
with tab2:
    notes = st.text_area("Paste your study notes here:", key="notes")
    if st.button("Summarize Notes", key="summarize_btn"):
        if notes.strip() == "":
            st.warning("Please paste some notes first.")
        else:
            with st.spinner("AI is summarizing..."):
                prompt = f"Summarize the following notes in simple language:\n{notes}"
                summary = model.generate_content(prompt)
                st.subheader("📄 Summary")
                st.write(summary.text)

# 3️⃣ Interactive Quiz 
with tab3:
    st.subheader("🎯 Quiz Me")

    if "quiz_questions" not in st.session_state:
        st.session_state.quiz_questions = None
        st.session_state.quiz_answers = None
        st.session_state.user_answers = {}

    quiz_topic = st.text_input("Enter a topic for quiz:", key="quiz_topic")

    if st.button("Generate Quiz"):
        if quiz_topic.strip() == "":
            st.warning("Please enter a topic.")
        else:
            with st.spinner("Generating quiz..."):
                prompt = f"""
Create 5 multiple choice questions on '{quiz_topic}'.

Format EXACTLY like this:
Q: question
A) option
B) option
C) option
D) option
Answer: A

Repeat for all 5 questions.
"""
                quiz_text = model.generate_content(prompt).text

                questions = quiz_text.strip().split("Q:")
                parsed_questions = []
                correct_answers = []

                for q in questions[1:]:
                    lines = q.strip().split("\n")
                    question = lines[0]
                    options = lines[1:5]
                    answer = lines[5].replace("Answer:", "").strip()
                    parsed_questions.append((question, options))
                    correct_answers.append(answer)

                st.session_state.quiz_questions = parsed_questions
                st.session_state.quiz_answers = correct_answers
                st.session_state.user_answers = {}

    if st.session_state.quiz_questions:
        st.markdown("### 📝 Answer the quiz:")

        for i, (question, options) in enumerate(st.session_state.quiz_questions):
            st.markdown(f"**Q{i+1}. {question}**")
            choice = st.radio(
                "Select your answer:",
                options,
                index=None,
                key=f"q_{i}"
            )
            if choice:
                st.session_state.user_answers[i] = choice[0]

        if st.button("Submit Quiz"):
            score = 0
            st.subheader("📊 Results:")

            for i, correct in enumerate(st.session_state.quiz_answers):
                user = st.session_state.user_answers.get(i, "None")
                if user == correct:
                    st.success(f"Q{i+1}: Correct ✅ ({user})")
                    score += 1
                else:
                    st.error(f"Q{i+1}: Wrong ❌ (Your: {user}, Correct: {correct})")

            st.info(f"🎯 Final Score: {score} / {len(st.session_state.quiz_answers)}")

# 4️⃣ Generate Flashcards 
with tab4:
    flashcard_topic = st.text_input(
        "Enter a topic for flashcards:", key="flashcards"
    )
    if st.button("Generate Flashcards", key="flashcard_btn"):
        if flashcard_topic.strip() == "":
            st.warning("Please enter a topic.")
        else:
            with st.spinner("AI is generating flashcards..."):
                prompt = f"""
Create 5 flashcards for the topic '{flashcard_topic}'.

Rules:
- Only output like this:
Q: [question text]
A: [answer text]

- Answers should be clear and complete
- Avoid symbols like ** or *
"""
                flashcards = model.generate_content(prompt)
                text = flashcards.text.strip()

                raw_cards = text.split("Q:")
                for i, card in enumerate(raw_cards[1:], start=1):
                    qa = card.strip()
                    if "A:" in qa:
                        question, answer = qa.split("A:", 1)
                        with st.expander(f"📘 Flashcard {i}: {question.strip()}"):
                            st.markdown(f"**Answer:** {answer.strip()}")
                    else:
                        st.write(qa)
