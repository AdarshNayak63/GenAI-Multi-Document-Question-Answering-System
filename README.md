# 📄 GenAI Multi-Document Question Answering System

A Generative AI–powered document question-answering application built using LangChain, LangGraph, Retrieval-Augmented Generation (RAG), Google Gemini, and FAISS. The system allows users to upload documents and ask questions that are answered strictly based on the document content.

---

## 🚀 Features

- Upload and process multiple document formats:
  - PDF (.pdf)
  - Text (.txt)
  - Word (.docx)
- Retrieval-Augmented Generation (RAG) for grounded answers
- Controlled multi-step reasoning using LangGraph
- Semantic search using FAISS vector store
- Google Gemini (`gemini-pro`) for answer generation
- Local embeddings using HuggingFace Sentence Transformers
- Simple web-based UI
- Secure API key handling using environment variables

---

## 🧠 Architecture Overview

User
│
│ Upload Document / Ask Question
▼
FastAPI Backend
│
├── Document Loaders (PDF / TXT / DOCX)
│
├── Text Splitter
│
├── Embeddings (HuggingFace - local)
│
├── FAISS Vector Store
│
├── LangGraph (retrieve → generate)
│
└── Gemini LLM (Answer Generation)


---

## 🛠️ Tech Stack

| Component | Technology |
|---------|------------|
| Backend | FastAPI |
| LLM | Google Gemini (`gemini-pro`) |
| RAG Framework | LangChain |
| Orchestration | LangGraph |
| Vector Store | FAISS |
| Embeddings | HuggingFace (`all-MiniLM-L6-v2`) |
| Frontend | HTML + JavaScript |
| Environment Management | python-dotenv |

---

## 📂 Project Structure



GenAI-Multi-Document-Question-Answering-System/
│
├── app.py
├── requirements.txt
├── .env
│
├── data/
│
├── templates/
│ └── index.html
│
└── README.md


---

## 🔑 Environment Variables

Create a `.env` file in the project root:



GOOGLE_API_KEY=your_gemini_api_key_here


⚠️ Do not commit API keys to version control.

---

## 📦 Installation

### 1. Clone the repository


git clone https://github.com/AdarshNayak63/GenAI-Multi-Document-Question-Answering-System.git

cd GenAI-Multi-Document-Question-Answering-System


### 2. Create a virtual environment


python -m venv venv
venv\Scripts\activate


### 3. Install dependencies


pip install -r requirements.txt


---

## ▶️ Running the Application



uvicorn app:app --reload --port 7000


Open in browser:


http://localhost:7000


---

## 📖 How It Works

1. User uploads a document
2. Document is loaded and split into chunks
3. Chunks are embedded using a local HuggingFace model
4. Embeddings are stored in FAISS
5. User asks a question
6. Relevant chunks are retrieved
7. Gemini generates an answer strictly from the retrieved context

---

## 🔐 Why Local Embeddings?

Google Gemini free tier does not provide embedding quota.

To avoid billing issues:
- Local HuggingFace embeddings are used
- Gemini is used only for text generation

This makes the system cost-efficient and production-friendly.

---

## 🧪 Supported File Types

| File Type | Loader |
|---------|--------|
| PDF | PyPDFLoader |
| DOCX | UnstructuredWordDocumentLoader |
| TXT | TextLoader |

---

## ⚠️ Known Limitations

- Single document indexed at a time
- Stateless question answering (no chat history)
- No source citation in responses

---

## 🛣️ Future Enhancements

- Multi-document support
- Chat memory
- Source document citations
- Streaming responses
- Answer grounding evaluation

---

## 📌 Resume Description

GenAI Multi-Document Question Answering System  
Built a Retrieval-Augmented Generation (RAG) application using LangChain, LangGraph, FAISS, and Google Gemini. Implemented semantic search using local HuggingFace embeddings and controlled multi-step reasoning to generate grounded answers from uploaded documents. Developed a FastAPI backend with a lightweight web UI.

---

## 🧠 Key Learnings

- End-to-end RAG implementation
- LangGraph workflow orchestration
- Document parsing and encoding handling
- Debugging API quota and model errors
- Secure secret management using environment variables

---

## 📝 License

This project is for learning and educational purposes only.

---

## 🙌 Acknowledgements

- LangChain
- LangGraph
- Google Gemini
- HuggingFace
- FAISS