"""FastAPI interface for transparent local knowledge retrieval."""
from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from main import load_retriever


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.engine = load_retriever()
    yield


app = FastAPI(title="Doc Retrieval", version="1.0.0", lifespan=lifespan)


class SearchRequest(BaseModel):
    query: str = Field(min_length=1, max_length=1000)
    k: int = Field(default=3, ge=1, le=8)


@app.get("/")
def home():
    return FileResponse(Path(__file__).with_name("demo.html"))


@app.get("/health")
def health():
    return {"status": "ready"}


@app.post("/search")
def search(payload: SearchRequest):
    sources = app.state.engine.search(payload.query, payload.k)
    return {"status": "evidence_found" if sources else "insufficient_evidence",
            "sources": sources}
