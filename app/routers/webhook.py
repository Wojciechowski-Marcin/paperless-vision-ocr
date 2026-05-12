from fastapi import APIRouter, Depends, Body
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Job
from pydantic import BaseModel

router = APIRouter()

class WebhookPayload(BaseModel):
    document_id: int

@router.post("/webhook")
async def paperless_webhook(
    payload: WebhookPayload,
    db: Session = Depends(get_db)
):
    """Paperless-ngx post-consume webhook endpoint."""
    # Check if a pending job already exists for this document
    existing = db.query(Job).filter(Job.document_id == payload.document_id, Job.status == "pending").first()
    if existing:
        return {"status": "already_queued", "job_id": existing.id}

    job = Job(document_id=payload.document_id, status="pending")
    db.add(job)
    db.commit()
    db.refresh(job)
    return {"status": "queued", "job_id": job.id}
