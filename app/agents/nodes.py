from __future__ import annotations

import re
from typing import TYPE_CHECKING

from app.config import Settings
from app.rag.store import DocumentChunk, SearchResult, VectorStore

if TYPE_CHECKING:
    from app.agents.state import AgentState


def _tokenize(text: str) -> set[str]:
    return {t.lower() for t in re.findall(r"[a-zA-Z0-9]{3,}", text)}


def _format_context(results: list[SearchResult]) -> str:
    parts: list[str] = []
    for i, r in enumerate(results, start=1):
        parts.append(f"[{i}] ({r.chunk.source}) {r.chunk.content}")
    return "\n\n".join(parts)


def _to_search_results(retrieved: list[dict]) -> list[SearchResult]:
    return [
        SearchResult(
            chunk=DocumentChunk(
                id=i,
                source=d["source"],
                content=d["content"],
            ),
            score=d["score"],
        )
        for i, d in enumerate(retrieved)
    ]


def _offline_draft(question: str, results: list[SearchResult]) -> str:
    if not results:
        return "No relevant documents were found for this question."
    top = results[0].chunk.content
    sentences = re.split(r"(?<=[.!?])\s+", top)
    lead = sentences[0] if sentences else top
    return f"Based on NexusOps policy documents: {lead}"


def _grounding_score(answer: str, results: list[SearchResult]) -> float:
    if not results or not answer.strip():
        return 0.0
    answer_tokens = _tokenize(answer)
    if not answer_tokens:
        return 0.0
    corpus_tokens: set[str] = set()
    for r in results:
        corpus_tokens |= _tokenize(r.chunk.content)
    overlap = answer_tokens & corpus_tokens
    return len(overlap) / len(answer_tokens)


def _llm_call(settings: Settings, system: str, user: str) -> str:
    from langchain_openai import ChatOpenAI

    llm = ChatOpenAI(
        model=settings.openai_model,
        api_key=settings.openai_api_key,
        temperature=0.2,
    )
    response = llm.invoke(
        [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ]
    )
    return str(response.content).strip()


class AgentNodes:
    def __init__(self, store: VectorStore, settings: Settings) -> None:
        self.store = store
        self.settings = settings

    def researcher(self, state: AgentState) -> dict:
        results = self.store.search(state["question"], top_k=self.settings.top_k)
        retrieved = [
            {
                "source": r.chunk.source,
                "content": r.chunk.content,
                "score": r.score,
            }
            for r in results
        ]
        summary = _format_context(results) if results else "No documents retrieved."
        return {
            "retrieved": retrieved,
            "trace": [{"agent": "researcher", "output": summary}],
        }

    def synthesizer(self, state: AgentState) -> dict:
        question = state["question"]
        results = _to_search_results(state.get("retrieved", []))

        if self.settings.llm_enabled:
            context = _format_context(results)
            draft = _llm_call(
                self.settings,
                system=(
                    "You are a policy assistant for NexusOps. "
                    "Answer only using the provided context. Be concise."
                ),
                user=f"Context:\n{context}\n\nQuestion: {question}",
            )
        else:
            draft = _offline_draft(question, results)

        return {
            "draft_answer": draft,
            "trace": [{"agent": "synthesizer", "output": draft}],
        }

    def critic(self, state: AgentState) -> dict:
        draft = state.get("draft_answer", "")
        results = _to_search_results(state.get("retrieved", []))

        if self.settings.llm_enabled:
            context = _format_context(results)
            critique = _llm_call(
                self.settings,
                system=(
                    "You are a grounding critic. Reply with PASS or FAIL and a short reason. "
                    "FAIL if the answer is not supported by the context."
                ),
                user=f"Context:\n{context}\n\nAnswer:\n{draft}",
            )
            grounded = critique.upper().startswith("PASS")
        else:
            score = _grounding_score(draft, results)
            grounded = score >= self.settings.grounding_threshold
            critique = (
                f"Grounding score {score:.2f} — "
                f"{'PASS' if grounded else 'FAIL'} (threshold {self.settings.grounding_threshold})"
            )

        final = draft if grounded else (
            "I cannot provide a confident answer grounded in the available NexusOps documents. "
            "Please rephrase or consult the original policy files."
        )

        return {
            "critique": critique,
            "grounded": grounded,
            "final_answer": final,
            "trace": [{"agent": "critic", "output": critique}],
        }
