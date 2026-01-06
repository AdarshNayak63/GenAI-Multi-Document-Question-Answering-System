import os
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.embeddings import HuggingFaceEmbeddings

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    UnstructuredWordDocumentLoader
)

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langgraph.graph import StateGraph
from dotenv import load_dotenv
from typing import TypedDict, List

load_dotenv()

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

UPLOAD_DIR = "data"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# ---------------- OPENAI SETUP ----------------
llm = ChatGoogleGenerativeAI(
    model="models/gemma-3-1b-it",
    temperature=0
)

embeddings = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"
)


# ---------------------------------------------

vectorstore = None  # global store


# -------- LangGraph State --------
class GraphState(TypedDict):
    question: str
    docs: List[Document]
    answer: str


# -------- Graph Nodes --------
def retrieve_docs(state: GraphState):
    docs = vectorstore.similarity_search(state["question"], k=4)
    return {"docs": docs}


def generate_answer(state: GraphState):
    context = "\n\n".join([d.page_content for d in state["docs"]])

    prompt = f"""
Answer the question ONLY using the context below.
If the answer is not in the context, say "I don't know".

Context:
{context}

Question:
{state['question']}
"""

    response = llm.invoke(prompt)
    return {"answer": response.content}


# -------- Build Graph --------
graph = StateGraph(GraphState)
graph.add_node("retrieve", retrieve_docs)
graph.add_node("generate", generate_answer)

graph.set_entry_point("retrieve")
graph.add_edge("retrieve", "generate")

rag_graph = graph.compile()


# -------- Routes --------
@app.get("/", response_class=HTMLResponse)
async def home():
    with open("templates/index.html") as f:
        return f.read()


@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    global vectorstore

    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as f:
        f.write(await file.read())

    # Load document
    # if file.filename.endswith(".pdf"):
    #     loader = PyPDFLoader(file_path)
    # else:
    #     loader = TextLoader(file_path)

    if file.filename.endswith(".pdf"):
        loader = PyPDFLoader(file_path)

    elif file.filename.endswith(".docx"):
        loader = UnstructuredWordDocumentLoader(file_path)

    else:
        loader = TextLoader(file_path, encoding="utf-8")


    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = splitter.split_documents(docs)

    vectorstore = FAISS.from_documents(chunks, embeddings)

    return {"message": "File uploaded and indexed successfully"}


@app.post("/ask")
async def ask_question(question: str = Form(...)):
    if vectorstore is None:
        return JSONResponse(
            {"error": "Upload a document first"},
            status_code=400
        )

    result = rag_graph.invoke({"question": question})
    return {"answer": result["answer"]}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=7000)
