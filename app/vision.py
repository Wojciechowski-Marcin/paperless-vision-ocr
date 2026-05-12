import httpx
import json
import re
from .config import settings

class VisionClient:
    def __init__(self):
        self.url = f"{settings.OLLAMA_URL.rstrip('/')}/api/chat"

    async def process_image(self, image_b64: str) -> dict:
        """Sends an image to Ollama and returns the structured JSON response."""
        payload = {
            "model": settings.OLLAMA_MODEL,
            "messages": [
                {
                    "role": "user",
                    "content": settings.OLLAMA_PROMPT,
                    "images": [image_b64]
                }
            ],
            "stream": False,
            "format": "json"  # Ollama supports forcing JSON output
        }

        async with httpx.AsyncClient(timeout=300.0) as client:
            resp = await client.post(self.url, json=payload)
            resp.raise_for_status()
            
            result = resp.json()
            content = result.get("message", {}).get("content", "")
            
            # Sometimes models wrap JSON in markdown blocks
            content = re.sub(r"```json\s*", "", content)
            content = re.sub(r"```\s*", "", content)
            
            try:
                return json.loads(content)
            except json.JSONDecodeError:
                # Fallback: try to find anything that looks like JSON
                match = re.search(r"\{.*\}", content, re.DOTALL)
                if match:
                    return json.loads(match.group())
                raise ValueError(f"Could not parse JSON from Ollama response: {content}")

vision_client = VisionClient()
