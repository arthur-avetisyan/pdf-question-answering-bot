# 📄 PDF Question Answering Bot

A simple **PDF Question Answering (QA) bot** built using **LangChain**, **Google Gemini**, and **FAISS**.

This project allows you to upload a PDF document, create embeddings, store them in a vector database, and ask natural language questions about the content.

---

## 🚀 Features

- Load and parse PDF documents
- Split text into semantic chunks
- Generate embeddings using Google Gemini
- Store embeddings in FAISS vector database
- Retrieve relevant chunks for a question
- Generate accurate answers using an LLM
- Runnable-based LangChain architecture (modern & future-proof)

---

## 🧠 Tech Stack

- Python 3.10+
- LangChain (Runnable-based chains)
- Google Gemini (LLM + Embeddings)
- FAISS (Vector Store)
- PyPDF (PDF Loader)

---

## ⚙️ Installation

1️) Clone the repository
git clone <your-repo-url>
cd PDF_QA_Bot

2) Create and activate virtual environment
python -m venv .venv
.venv\Scripts\activate   # Windows

3) Install dependencies
pip install -r requirements.txt

## 🔑 Environment Variables

Create a .env file in the project root directory:
GOOGLE_API_KEY=your_api_key_here

## ▶️ Usage

Run the application:
python app.py
Then ask questions like:
What is this document about?
Summarize section 2.

## 📝 Notes

Make sure your Google Gemini API key is active
FAISS runs locally (no cloud dependency)
This project uses Runnable-based LangChain chains

## 📄 License

This project is for educational purposes.

