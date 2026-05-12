# Paperless Vision OCR

**Paperless Vision OCR** is an AI-powered vision OCR and metadata classification service designed to augment [Paperless-ngx](https://github.com/paperless-ngx/paperless-ngx). It leverages modern Vision Large Language Models (VLMs) via [Ollama](https://ollama.com/) to provide high-quality transcription and structured metadata extraction.

## Motivation

The built-in OCR in Paperless-ngx (Tesseract) is highly efficient for digital-first PDFs but often struggles with:
- **Handwritten notes and forms.**
- Low-quality scans or complex layouts.
- Non-standard document types that require semantic understanding to classify.

This project was created to solve these challenges by using Vision AI (like `minicpm-v` or `llama3-vision`) to "see" the document thumbnails, providing superior transcription for handwritten text and intelligent metadata suggestions (titles, dates, and types) based on actual document content.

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
