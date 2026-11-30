
import streamlit as st
import requests
import re
from pypdf import PdfReader
from pathlib import Path

st.set_page_config(
    page_title="Resume RAG Chatbot",
    page_icon="🤖"
)

st.title("🤖 Resume RAG Chatbot")
st.caption("Ask questions about my skills, projects and experience.")

RESUME_PATH = Path("resume.pdf")
OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "llama3.2:3b"


def load_resume():
    if not RESUME_PATH.exists():
        raise FileNotFoundError(
            "resume.pdf not found in the project folder."
        )

    reader = PdfReader(str(RESUME_PATH))
    text = "\n".join(
        page.extract_text() or ""
        for page in reader.pages
    )

    if not text.strip():
        raise ValueError(
            "Could not extract text from the PDF."
        )

    return text


def chunk_text(text, chunk_size=700, overlap=120):
    words = text.split()
    chunks = []

    start = 0
    while start < len(words):
        end = start + chunk_size
        chunk = " ".join(words[start:end])
        chunks.append(chunk)
        start += chunk_size - overlap

    return chunks


def retrieve_chunks(question, chunks, top_k=4):
    def tokenize(text):
        return set(
            re.findall(r"\b[a-zA-Z0-9+#.]+\b", text.lower())
        )

    question_words = tokenize(question)

    scored_chunks = []

    for chunk in chunks:
        chunk_words = tokenize(chunk)
        score = len(question_words & chunk_words)

        if score > 0:
            scored_chunks.append((score, chunk))

    scored_chunks.sort(
        key=lambda item: item[0],
        reverse=True
    )

    return [
        chunk for score, chunk in scored_chunks[:top_k]
    ]


@st.cache_data
def prepare_resume():
    text = load_resume()
    chunks = chunk_text(text)
    return chunks


try:
    chunks = prepare_resume()
    st.success("Resume loaded successfully!")
except Exception as error:
    st.error(str(error))
    st.stop()


def ask_question(question):
    relevant_chunks = retrieve_chunks(question, chunks)

    if not relevant_chunks:
        return (
            "I couldn't find relevant information "
            "about that in my resume."
        )

    context = "\n\n".join(relevant_chunks)

    prompt = f"""
You are my professional resume assistant.

Answer the recruiter's question using ONLY the resume context.
Do not invent skills, frameworks, experience, or achievements.
If the answer is not present in the context, say:
"This information is not mentioned in my resume."

Answer in first person, professionally and naturally.
Keep the answer concise.

RESUME CONTEXT:
{context}

QUESTION:
{question}
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "stream": False,
            "options": {
                "temperature": 0
            }
        },
        timeout=120
    )

    response.raise_for_status()

    return response.json()["message"]["content"]


if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.chat_input(
    "Ask a question about my resume..."
)

if question:
    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching resume and generating answer..."):
            try:
                answer = ask_question(question)
                st.write(answer)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer
                    }
                )

            except requests.exceptions.ConnectionError:
                st.error(
                    "Could not connect to Ollama. "
                    "Make sure Ollama is running."
                )

            except Exception as error:
                st.error(f"Error: {error}")
