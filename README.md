# 🤖 Resume AI Chatbot

A locally running AI chatbot that answers questions about my skills, projects, education, and experience using my resume as context.

## 🚀 Features

- Extracts text from PDF resumes using PyPDF
- Uses Ollama to run a local LLM
- Powered by Llama 3.2
- Generates resume-based answers
- Provides an interactive chat interface using Streamlit
- Uses prompt instructions to reduce inaccurate or invented information

## 🛠️ Technologies Used

- Python
- Streamlit
- Ollama
- Llama 3.2
- PyPDF
- Requests

## ⚙️ Setup and Installation

1. Clone the repository:

   `git clone https://github.com/Krishnaveni6080/resume-ai-chatbot.git`

2. Navigate into the project folder:

   `cd resume-ai-chatbot`

3. Create and activate a virtual environment:

   `python -m venv .venv`

4. Install dependencies:

   `pip install -r requirements.txt`

5. Install Ollama and download the model:

   `ollama pull llama3.2:3b`

6. Place your own PDF resume in the project folder and name it:

   `resume.pdf`

7. Run the application:

   `streamlit run app.py`

## 🔒 Privacy

The actual resume PDF is excluded from this public repository. Users must provide their own resume locally.

## 👩‍💻 Author

**Krishnaveni S**

GitHub: [Krishnaveni6080](https://github.com/Krishnaveni6080)
