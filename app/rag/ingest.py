from __future__ import annotations

from pathlib import Path

from app.config import Settings
from app.rag.store import DocumentChunk, VectorStore


def _split_text(text: str, chunk_size: int, overlap: int) -> list[str]:
    text = text.strip()
    if not text:
        return []
    if len(text) <= chunk_size:
        return [text]

    chunks: list[str] = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        if end >= len(text):
            break
        start = max(end - overlap, start + 1)
    return chunks


def load_markdown_files(corpus_dir: Path) -> list[tuple[str, str]]:
    if not corpus_dir.exists():
        return []
    docs: list[tuple[str, str]] = []
    for path in sorted(corpus_dir.glob("*.md")):
        docs.append((path.name, path.read_text(encoding="utf-8")))
    return docs


def build_chunks(
    documents: list[tuple[str, str]],
    chunk_size: int,
    chunk_overlap: int,
) -> list[DocumentChunk]:
    chunks: list[DocumentChunk] = []
    chunk_id = 0
    for source, content in documents:
        for piece in _split_text(content, chunk_size, chunk_overlap):
            chunks.append(DocumentChunk(id=chunk_id, source=source, content=piece))
            chunk_id += 1
    return chunks


def ingest_corpus(store: VectorStore, settings: Settings) -> tuple[int, int]:
    documents = load_markdown_files(settings.corpus_dir)
    chunks = build_chunks(documents, settings.chunk_size, settings.chunk_overlap)
    store.clear()
    store.add_chunks(chunks)
    return len(documents), len(chunks)
