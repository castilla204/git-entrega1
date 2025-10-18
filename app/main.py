from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException

from app.agents.graph import build_graph
from app.config import get_settings
from app.models import (
    AskRequest,
    AskResponse,
    AgentTrace,
    HealthResponse,
    IngestRequest,
    IngestResponse,
    SourceChunk,
)
from app.rag.ingest import ingest_corpus
from app.rag.store import VectorStore

store = VectorStore()
graph = None


@asynccontextmanager
async def lifespan(_: FastAPI):
    global graph
    settings = get_settings()
    ingest_corpus(store, settings)
    graph = build_graph(store, settings)
    yield


app = FastAPI(title="Agentic RAG", version="0.1.0", lifespan=lifespan)


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    settings = get_settings()
    return HealthResponse(
        status="ok",
        llm_enabled=settings.llm_enabled,
        chunks_indexed=store.size,
    )


@app.post("/ask", response_model=AskResponse)
def ask(body: AskRequest) -> AskResponse:
    if graph is None:
        raise HTTPException(status_code=503, detail="Graph not initialized")
    settings = get_settings()
    result = graph.invoke(
        {
            "question": body.question,
            "retrieved": [],
            "draft_answer": "",
            "critique": "",
            "grounded": False,
            "final_answer": "",
            "trace": [],
        }
    )
    sources = [
        SourceChunk(source=r["source"], content=r["content"], score=r["score"])
        for r in result.get("retrieved", [])
    ]
    trace = [
        AgentTrace(agent=t["agent"], output=t["output"])
        for t in result.get("trace", [])
    ]
    return AskResponse(
        answer=result.get("final_answer", ""),
        sources=sources,
        grounded=bool(result.get("grounded")),
        mode="llm" if settings.llm_enabled else "offline",
        trace=trace,
    )


@app.post("/ingest", response_model=IngestResponse)
def ingest(body: IngestRequest | None = None) -> IngestResponse:
    global graph
    settings = get_settings()
    if body is None:
        body = IngestRequest()
    if body.rebuild:
        docs, chunks = ingest_corpus(store, settings)
        graph = build_graph(store, settings)
        return IngestResponse(documents_indexed=docs, chunks_indexed=chunks)
    return IngestResponse(documents_indexed=0, chunks_indexed=store.size)
