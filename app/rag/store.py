from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

from app.rag.embeddings import TfidfEmbedder


@dataclass
class DocumentChunk:
    id: int
    source: str
    content: str


@dataclass
class SearchResult:
    chunk: DocumentChunk
    score: float


class VectorStore:
    """In-memory vector store backed by TF-IDF cosine similarity."""

    def __init__(self) -> None:
        self._embedder = TfidfEmbedder()
        self._chunks: list[DocumentChunk] = []
        self._matrix = None

    @property
    def size(self) -> int:
        return len(self._chunks)

    def clear(self) -> None:
        self._chunks = []
        self._matrix = None
        self._embedder = TfidfEmbedder()

    def add_chunks(self, chunks: list[DocumentChunk]) -> None:
        if not chunks:
            return
        texts = [c.content for c in chunks]
        start_id = len(self._chunks)
        for i, chunk in enumerate(chunks):
            chunk.id = start_id + i
        self._chunks.extend(chunks)
        self._matrix = self._embedder.fit_transform([c.content for c in self._chunks])

    def search(self, query: str, top_k: int = 4) -> list[SearchResult]:
        if not self._chunks or self._matrix is None:
            return []
        query_vec = self._embedder.transform([query])
        scores = cosine_similarity(query_vec, self._matrix).flatten()
        ranked = np.argsort(scores)[::-1][:top_k]
        results: list[SearchResult] = []
        for idx in ranked:
            score = float(scores[idx])
            if score <= 0:
                continue
            results.append(SearchResult(chunk=self._chunks[int(idx)], score=score))
        return results
