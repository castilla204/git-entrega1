from __future__ import annotations

from pathlib import Path

from app.config import Settings
from app.rag.ingest import ingest_corpus, load_markdown_files, build_chunks
from app.rag.store import VectorStore


def test_load_corpus_files() -> None:
    root = Path(__file__).resolve().parent.parent
    docs = load_markdown_files(root / "data" / "corpus")
    assert len(docs) >= 3
    names = {name for name, _ in docs}
    assert "access_policy.md" in names


def test_ingest_and_search() -> None:
    root = Path(__file__).resolve().parent.parent
    settings = Settings(corpus_dir=root / "data" / "corpus", top_k=3)
    store = VectorStore()
    docs, chunks = ingest_corpus(store, settings)
    assert docs >= 3
    assert chunks == store.size

    results = store.search("MFA multi-factor authentication VPN", top_k=2)
    assert len(results) > 0
    assert results[0].score > 0
    assert "access_policy" in results[0].chunk.source


def test_chunk_splitting() -> None:
    text = "A" * 600
    chunks = build_chunks([("test.md", text)], chunk_size=200, chunk_overlap=20)
    assert len(chunks) >= 2
