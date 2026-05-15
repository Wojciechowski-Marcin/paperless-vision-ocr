# Semantic Document Pipeline

**Semantic document processing and metadata extraction using Vision Language Models (VLMs) and async workers.**

An AI-powered document intelligence service that augments traditional OCR with semantic understanding. It leverages modern Vision Large Language Models to extract structured metadata and provide high-fidelity transcriptions of complex or handwritten documents.

## Key Features

- **VLM-Powered Extraction**: Uses models like `minicpm-v` or `llama3-vision` via Ollama for deep document analysis.
- **Asynchronous Processing**: Robust worker-based architecture using FastAPI and background tasks to handle high-volume document ingestion.
- **Structured Metadata**: Automatically identifies document types, dates, and key fields using semantic context rather than just keyword matching.
- **HTMX Dashboard**: Real-time monitoring of the processing queue and historical jobs.

---
*Topics: vlm, ocr, vision-ai, fastapi, document-processing*


## Setup

### 1. Paperless-ngx Side

Create a notification script `pvocr-notify.sh` and mount it into your Paperless container:

```bash
#!/bin/sh
# pvocr-notify.sh
curl -sf -X POST "${PVOCR_URL:-http://paperless-vision-ocr:8000}/webhook" \
  -H "Content-Type: application/json" \
  -d "{\"document_id\": $DOCUMENT_ID}" || true
```

Configure Paperless to use this script in your `docker-compose.yml`:

```yaml
environment:
  - PAPERLESS_POST_CONSUME_SCRIPT=/usr/local/bin/pvocr-notify.sh
```

### 2. Paperless Vision OCR Side

1. Copy `.env.example` to `.env` and fill in your details.
2. Run with Docker Compose:

```bash
docker compose up -d
```

## Configuration

| Variable | Description | Default |
|----------|-------------|---------|
| `PAPERLESS_URL` | URL of your Paperless-ngx instance | `http://localhost:8000` |
| `PAPERLESS_TOKEN` | API Token for Paperless-ngx | - |
| `OLLAMA_URL` | URL of your Ollama instance | `http://localhost:11434` |
| `OLLAMA_MODEL` | Vision model to use | `minicpm-v` |
| `WORKER_CONCURRENCY` | Number of simultaneous jobs | `1` |

## Development

This project uses `uv` for dependency management.

```bash
uv sync
uvicorn app.main:app --reload
```
