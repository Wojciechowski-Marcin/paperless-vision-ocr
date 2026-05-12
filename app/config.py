from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

class Settings(BaseSettings):
    # Paperless Settings
    PAPERLESS_URL: str = "http://localhost:8000"
    PAPERLESS_TOKEN: str = ""
    
    # Ollama Settings
    OLLAMA_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "minicpm-v"
    OLLAMA_PROMPT: str = (
        "TASK: Extract metadata from the provided document image for Paperless-ngx. "
        "Analyze the text and visual content. Output ONLY valid raw JSON. "
        "The JSON should contain: 'title' (YYYY-MM-DD - description), 'date' (YYYY-MM-DD), "
        "'tags' (list of relevant labels), 'correspondent' (sender/company), "
        "'document_type' (e.g., invoice, letter, medical), and 'content' (a concise markdown OCR summary)."
    )
    
    # App Settings
    DB_PATH: str = "data/jobs.db"
    WORKER_CONCURRENCY: int = 1
    POLL_INTERVAL: int = 5  # Seconds for worker to poll DB
    
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()

# Ensure data directory exists
Path(settings.DB_PATH).parent.mkdir(parents=True, exist_ok=True)
