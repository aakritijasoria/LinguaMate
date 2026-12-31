
# 🌸 LinguaMate – AI Language Learning Platform

LinguaMate is an AI-powered language learning web application designed to help users improve their English writing and communication skills through interactive AI assistance.

## ✨ Features

- **AI Sentence Correction:** Identifies grammatical mistakes and provides corrected sentences.
- **Detailed Explanations:** Explains errors and provides useful learning tips.
- **AI Tutor Chatbot:** Allows users to interact with an AI tutor and practice English.
- **Chat History:** Saves previous conversations for easy access.
- **Learning Experience:** Provides an interactive environment for language practice.
- **Dark & Light Mode:** Offers a customizable interface.
- **Responsive UI:** Provides an intuitive user experience.

## 🛠️ Tech Stack

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python, Django
- **Database:** SQLite
- **AI Integration:** Gemini API
- **Development Tools:** Visual Studio Code, Git, GitHub

## 📂 Project Structure

```text
LinguaMate/
│
├── linguamate/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── tutor/
│   ├── migrations/
│   ├── static/
│   │   └── tutor/
│   │       └── style.css
│   ├── templates/
│   │   └── tutor/
│   │       ├── home.html
│   │       └── chatbot.html
│   ├── ai_service.py
│   ├── chat_service.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── .gitignore
├── manage.py
└── README.md
```

## 📸 Project Screenshots

### Homepage
![LinguaMate Homepage](screenshots/homepage.png)

### Sentence Correction
![Sentence Correction](screenshots/sentence-correction-1.png)

![Sentence Correction Explanation](screenshots/sentence-correction-2.png)

### AI Tutor Chatbot
![AI Tutor](screenshots/ai-tutor.png)

## ⚙️ Installation & Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/aakritijasoria/LinguaMate.git
   ```

2. Navigate to the project directory:

   ```bash
   cd LinguaMate
   ```

3. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   Windows:

   ```bash
   .venv\Scripts\activate
   ```

4. Install dependencies:

   ```bash
   pip install django python-dotenv
   ```

5. Configure your Gemini API key in a `.env` file:

   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

   Use the exact environment variable name expected by your project code.

6. Apply migrations:

   ```bash
   python manage.py migrate
   ```

7. Start the development server:

   ```bash
   python manage.py runserver
   ```

8. Open `http://127.0.0.1:8000/` in your browser.

## 🚀 Future Improvements

- Support for additional languages.
- Voice-based English practice.
- Personalized learning progress tracking.
- More interactive learning exercises.

## 👩‍💻 Developer

**Aakriti Jasoria**

GitHub: [@aakritijasoria](https://github.com/aakritijasoria)

---

⭐ If you find this project interesting, consider giving it a star!
