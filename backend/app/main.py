import os
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional
from dotenv import load_dotenv
from .services.pdf_service import extract_text_from_pdf
from .services.vector_store import VectorStore
from .services.gemini_client import GeminiClient
from .utils.sessions import SessionStore

load_dotenv()

app = FastAPI(title="Healthcare Chatbot API", version="0.1.0")

# CORS - restrict in production
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services (simple single-instance in-memory/persisted store)
DATA_DIR = os.environ.get("DATA_DIR", os.path.join(os.path.dirname(__file__), "..", "data"))
os.makedirs(DATA_DIR, exist_ok=True)

vector_store = VectorStore(persist_dir=os.path.join(DATA_DIR, "vector_store"))
session_store = SessionStore()
gemini_client = GeminiClient()

class HealthResp(BaseModel):
    status: str = "ok"

class SessionResp(BaseModel):
    session_id: str

class UploadResp(BaseModel):
    message: str
    pages: int
    session_id: str

class QueryReq(BaseModel):
    question: str = Field(min_length=3, max_length=1000)
    session_id: Optional[str] = None
    age: Optional[int] = Field(default=None, ge=0, le=120)

class Source(BaseModel):
    source_id: str
    score: float
    snippet: str

class QueryResp(BaseModel):
    answer: str
    sources: List[Source] = []
    used_fallback: bool = False
    disclaimer: str = "This chatbot is for informational purposes only and does not provide medical advice. Always consult a qualified healthcare professional."

@app.get("/health", response_model=HealthResp)
def health():
    return HealthResp()

@app.post("/session", response_model=SessionResp)
def create_session():
    sid = session_store.create_session()
    return SessionResp(session_id=sid)

@app.post("/upload", response_model=UploadResp)
async def upload_pdf(file: UploadFile = File(...), session_id: Optional[str] = Form(default=None)):
    if not file.filename.lower().endswith(".pdf") or (file.content_type and file.content_type != "application/pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")
    sid = session_id or session_store.create_session()

    try:
        content = await file.read()
        text_pages = extract_text_from_pdf(content)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to process PDF: {str(e)}")

    if not text_pages:
        raise HTTPException(status_code=400, detail="No extractable text found in PDF")

    # Index into vector store with session scoping
    vector_store.add_documents(session_id=sid, pages=text_pages, metadata={"filename": file.filename})

    return UploadResp(message="PDF uploaded and indexed", pages=len(text_pages), session_id=sid)

@app.post("/query", response_model=QueryResp)
async def query_docs(req: QueryReq):
    if not req.session_id:
        raise HTTPException(status_code=400, detail="session_id is required")

    # Vector search first
    results = vector_store.search(session_id=req.session_id, query=req.question, top_k=5)

    if results:
        # Build answer from snippets
        context = "\n\n".join([r.snippet for r in results])
        answer = (
            "Based on your documents: "
            + context[:1000]
            + ("..." if len(context) > 1000 else "")
        )
        sources = [Source(source_id=r.source_id, score=r.score, snippet=r.snippet[:300]) for r in results]
        return QueryResp(answer=answer, sources=sources, used_fallback=False)

    # Fallback to Gemini
    try:
        prompt = (
            "You are a helpful healthcare assistant. If the user's question requires medical advice, "
            "provide general information and advise consulting a healthcare professional. "
            f"User age: {req.age if req.age is not None else 'unknown'}. "
            f"Question: {req.question}"
        )
        gemini_answer = gemini_client.ask(prompt)
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"AI provider error: {str(e)}")

    return QueryResp(answer=gemini_answer, sources=[], used_fallback=True)
