from __future__ import annotations

from pydantic import BaseModel, Field


class AskRequest(BaseModel):
    question: str = Field(..., min_length=1, max_length=2000)


class SourceChunk(BaseModel):
    source: str
    content: str
    score: float


class AgentTrace(BaseModel):
    agent: str
    output: str


class AskResponse(BaseModel):
    answer: str
    sources: list[SourceChunk]
    grounded: bool
    mode: str
    trace: list[AgentTrace]


class IngestRequest(BaseModel):
    rebuild: bool = True


class IngestResponse(BaseModel):
    documents_indexed: int
    chunks_indexed: int


class HealthResponse(BaseModel):
    status: str
    llm_enabled: bool
    chunks_indexed: int
