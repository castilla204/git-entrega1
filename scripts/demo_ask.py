#!/usr/bin/env python3
"""CLI demo — ask a question against the running or embedded graph."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app.agents.graph import build_graph
from app.config import get_settings
from app.rag.ingest import ingest_corpus
from app.rag.store import VectorStore


def main() -> None:
    question = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "What is the MFA policy?"
    settings = get_settings()
    store = VectorStore()
    ingest_corpus(store, settings)
    graph = build_graph(store, settings)

    result = graph.invoke(
        {
            "question": question,
            "retrieved": [],
            "draft_answer": "",
            "critique": "",
            "grounded": False,
            "final_answer": "",
            "trace": [],
        }
    )

    output = {
        "question": question,
        "mode": "llm" if settings.llm_enabled else "offline",
        "answer": result.get("final_answer"),
        "grounded": result.get("grounded"),
        "sources": result.get("retrieved", []),
        "trace": result.get("trace", []),
    }
    print(json.dumps(output, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
