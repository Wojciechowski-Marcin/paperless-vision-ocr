import httpx
from .config import settings
import base64

class PaperlessClient:
    def __init__(self):
        self.base_url = settings.PAPERLESS_URL.rstrip("/")
        self.headers = {
            "Authorization": f"Token {settings.PAPERLESS_TOKEN}",
            "Accept": "application/json"
        }

    async def get_thumbnail(self, document_id: int) -> str:
        """Fetches the thumbnail for a document and returns it as a base64 string."""
        url = f"{self.base_url}/api/documents/{document_id}/thumb/"
        async with httpx.AsyncClient() as client:
            resp = await client.get(url, headers=self.headers)
            resp.raise_for_status()
            return base64.b64encode(resp.content).decode("utf-8")

    async def update_document(self, document_id: int, metadata: dict):
        """Updates document metadata in Paperless."""
        url = f"{self.base_url}/api/documents/{document_id}/"
        
        # Map our AI result to Paperless fields if necessary
        payload = {
            "title": metadata.get("title"),
            "created": metadata.get("date"),
            "content": metadata.get("content"),
            # Tags, correspondent, and document_type usually require IDs in Paperless.
            # For v1, we'll focus on title, date, and content.
            # TODO: Add logic to resolve name -> ID for tags/corrs/types
        }
        # Remove None values
        payload = {k: v for k, v in payload.items() if v is not None}

        async with httpx.AsyncClient() as client:
            resp = await client.patch(url, headers=self.headers, json=payload)
            resp.raise_for_status()
            return resp.json()

paperless_client = PaperlessClient()
