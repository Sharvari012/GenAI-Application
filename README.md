# 💌 QuickGreetings AI – AI-Powered Greeting Card Generator

## 📌 Project Overview

QuickGreetings AI is a Generative AI-powered application that creates personalized greeting card messages for different occasions.

Users can enter an occasion, recipient name, and preferred tone. The application uses Google's Gemini API to generate creative, meaningful, and personalized greeting messages.

## 🎯 Project Objective

The objective of this project is to build an AI-powered greeting message generator using Prompt Engineering, Google Gemini API, and Streamlit.

## ✨ Features
Test-Path ai_greeting_app\.streamlit\secrets.toml
- Generate personalized greeting messages.
- Support different occasions.
- Customize messages based on recipient.
- Choose a preferred writing tone.
- Generate creative messages using Google Gemini.
- Simple and interactive web interface.

## 🛠️ Technologies Used

- Python
- Streamlit
- Google Gemini API
- Prompt Engineering
- Git and GitHub

## 📂 Project Structure

```text
ai_greeting_app/
│
├── .streamlit/
│   └── secrets.toml
│
├── .gitignore
├── app.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Sharvari012/GenAI-Application.git
```

### 2. Navigate to the project folder

```bash
cd GenAI-Application
```

### 3. Install the required libraries

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a file named `secrets.toml` inside the `.streamlit` folder.

Add your API key:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

Never upload your actual API key to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

## 🚀 Application Workflow

1. User enters the occasion.
2. User enters the recipient.
3. User selects the desired tone.
4. Prompt Engineering creates instructions for Gemini.
5. Gemini generates a personalized greeting message.
6. Streamlit displays the generated message.

## 🔐 Security

The Gemini API key is stored securely using Streamlit Secrets and excluded from Git tracking through `.gitignore`.

## 👩‍💻 Developer

**Sharvari Makote**

Data Science and Generative AI Learner

## 📌 Project Type

Generative AI Practical Assignment – Assignment 10

---

⭐ If you find this project interesting, feel free to explore the repository!
