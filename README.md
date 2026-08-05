# Agentic RAG

Sistema RAG multi-agente sobre políticas IT ficticias de NexusOps. Tres agentes en LangGraph — **researcher** (recuperación), **synthesizer** (respuesta) y **critic** (grounding) — orquestan el flujo de preguntas y respuestas.

Funciona en modo **offline** con TF-IDF (sin API keys). Si defines `OPENAI_API_KEY`, usa LLM para síntesis y crítica.

## Requisitos

- Python 3.11+

## Instalación

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -r requirements.txt
cp .env.example .env     # opcional
```

## Ejecución

```bash
uvicorn app.main:app --reload --port 8000
```

Demo por CLI:

```bash
python scripts/demo_ask.py "¿Cuál es la política de MFA?"
```

## Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/health` | Estado del servicio e índice |
| POST | `/ask` | `{ "question": "..." }` → respuesta con fuentes y traza de agentes |
| POST | `/ingest` | Reindexa `data/corpus/` |

## Tests

```bash
pytest -q
```

## Docker

```bash
docker build -t agentic-rag .
docker run -p 8000:8000 agentic-rag
```

<!-- meta:desc -->
<!-- meta:sync 1785960932 -->

<!-- meta:sync 1785962260 -->

<!-- meta:sync 1785965727 -->
