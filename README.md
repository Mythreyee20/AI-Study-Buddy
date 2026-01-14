# 📘 AI Study Buddy

AI Study Buddy is an AI-powered learning assistant built to help students understand topics easily, summarize notes, take quizzes, and revise using flashcards.

This project is designed especially for students and internship demonstrations using Generative AI.

---

## 🚀 Features

- ✅ Explain any topic in simple student-friendly language  
- ✅ Summarize study notes quickly  
- ✅ Generate interactive quizzes with automatic evaluation  
- ✅ Create flashcards for quick revision  
- ✅ Clean and easy-to-use web interface  

---

## 🧠 Technologies Used

- Python  
- Streamlit (Web App Framework)  
- Google Gemini API (Generative AI)  

---

## 📂 Project Structure

AI_Study_Buddy/
│
├── app.py
├── README.md
└── .streamlit/
└── secrets.toml

---

## 🔑 API Key Setup

1. Go to https://aistudio.google.com  
2. Create a free Gemini API key  
3. Inside the project folder, create a file:
.streamlit/secrets.toml


4. Add your key:

```toml
GEMINI_API_KEY="YOUR_API_KEY_HERE"

▶️ How to Run the Project
Step 1: Install required packages
pip install streamlit google-generativeai

Step 2: Run the application
streamlit run app.py


The app will open automatically in your browser.

📸 Application Modules
📖 Topic Explainer
🧾 Notes Summarizer
🎯 Interactive Quiz System
🃏 Flashcards Generator

🎯 Use Case

Helps students learn difficult topics easily

Useful for quick revision before exams

Can be used as a personal AI study assistant

