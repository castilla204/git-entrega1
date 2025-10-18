from __future__ import annotations

from fastapi.testclient import TestClient

from app.main import app


def test_health() -> None:
    with TestClient(app) as client:
        resp = client.get("/health")
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "ok"
    assert data["llm_enabled"] is False
    assert data["chunks_indexed"] > 0


def test_ask_mfa_question() -> None:
    with TestClient(app) as client:
        resp = client.post("/ask", json={"question": "Is MFA required for VPN access?"})
    assert resp.status_code == 200
    data = resp.json()
    assert data["mode"] == "offline"
    assert "answer" in data and len(data["answer"]) > 0
    assert len(data["sources"]) > 0
    assert len(data["trace"]) == 3
    agents = {t["agent"] for t in data["trace"]}
    assert agents == {"researcher", "synthesizer", "critic"}


def test_ask_empty_question_rejected() -> None:
    with TestClient(app) as client:
        resp = client.post("/ask", json={"question": ""})
    assert resp.status_code == 422


def test_ingest_rebuild() -> None:
    with TestClient(app) as client:
        resp = client.post("/ingest", json={"rebuild": True})
    assert resp.status_code == 200
    data = resp.json()
    assert data["documents_indexed"] >= 3
    assert data["chunks_indexed"] > 0
