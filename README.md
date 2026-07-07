# WorkCode Agent

A FastAPI service exposing a legal-assistant agent specialized in the **Code du travail de la République Démocratique du Congo (RDC)**. The agent answers legal questions in French, grounded in the articles of the labor code, and streams responses over SSE.

## How it works

- **Agent** (`agent/`): a LangChain/LangGraph agent (`create_agent`) backed by `deepseek-chat` (via `langchain-deepseek`), with a system prompt instructing it to always cite article numbers and stay grounded in retrieved content.
- **Tools** (`agent/agent_tools/`):
  - `retrieve_context` — semantic (MMR) search over the vector store for concepts/keywords.
  - `get_article_by_number` — exact lookup of an article's text and structural context (title/chapter/section) from `data.yaml`.
  - `get_work_code_structure` — returns a natural-language outline of the whole code (titles, chapters, sections).
- **Indexing** (`agent/indexing/`): loads articles from `agent/agent_tools/work_code_functools/data.yaml`, splits them (`text_splitter.py`), and upserts them into a Pinecone index using Pinecone-hosted embeddings (`llama-text-embed-v2`).
- **Vector store** (`agent/vector_store.py`): `PineconeVectorStore` over a Pinecone serverless index.
- **API** (`app/`): FastAPI app with:
  - `GET /health` — health check.
  - `POST /indexing` — re-indexes all articles into Pinecone (password-protected via `INDEXING_PWD`).
  - `POST /agent/chat/stream` — streams the agent's answer as Server-Sent Events (SSE), one `token` event per message update plus a final `done` event. Optional Firebase App Check verification (`app/services/verify_app_check_token.py`) is scaffolded but currently disabled in the router.

## Requirements

- Python 3.11–3.13 (**not 3.14+** — `langchain-pinecone` requires `<3.14`; version pinned in `.python-version`)
- A Pinecone serverless index (1024 dimensions, cosine metric)
- API keys for DeepSeek (chat model) and Pinecone (embeddings + vector index)

## Setup

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Fill in `.env`:

| Variable | Description |
| --- | --- |
| `DEEPSEEK_API_KEY` | Used by the chat model (`deepseek-chat`) |
| `PINECONE_API_KEY` | Used for embeddings (`llama-text-embed-v2`) and the vector index |
| `PINECONE_INDEX_HOST` | Host URL of the Pinecone index (e.g. `https://<index>-<project>.svc.<env>.pinecone.io`) |
| `INDEXING_PWD` | Password required to trigger `/indexing` |
| `FIREBASE_SERVICE_ACCOUNT_FILE` | Path to a Firebase service account JSON (for App Check verification) |
| `LANGSMITH_TRACING`, `LANGSMITH_API_KEY` | Optional LangSmith tracing |

## Running

```bash
uvicorn app.main:app --reload
```

Index the articles (wipes and refreshes the Pinecone index):

```bash
curl -X POST http://127.0.0.1:8000/indexing \
  -H "Content-Type: application/json" \
  -d '{"password": "<INDEXING_PWD>"}'
```

Stream a chat response:

```bash
curl -N -X POST http://127.0.0.1:8000/agent/chat/stream \
  -H "Content-Type: application/json" \
  -d '{"messages": [{"role": "user", "content": "Quelles sont les règles sur les congés payés ?"}]}'
```

## Data

The labor code content lives in `agent/agent_tools/work_code_functools/data.yaml`, structured as titles → chapters → (optional) sections → articles. This file is the single source of truth for both the `get_article_by_number` / `get_work_code_structure` tools and the indexing pipeline.
