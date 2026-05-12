# Paperless Vision OCR

AI-powered vision OCR and metadata classification for Paperless-ngx. This service uses Ollama with Vision-capable models (like `minicpm-v` or `llama3-vision`) to automatically classify and OCR documents via thumbnails.

## Features

- **Asynchronous Processing**: Non-blocking queue system for document analysis.
- **Vision-based OCR**: Uses modern VLMs to extract structured data from document images.
- **Dashboard**: Real-time monitoring of the processing queue and history using HTMX.
- **Easy Integration**: Simple webhook-based integration with Paperless-ngx.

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
