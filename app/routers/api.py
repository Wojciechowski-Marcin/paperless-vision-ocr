from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Job

router = APIRouter()

@router.get("/jobs")
async def get_jobs(db: Session = Depends(get_db)):
    """Returns all jobs."""
    return db.query(Job).order_by(Job.created_at.desc()).all()

@router.post("/jobs/{job_id}/retry")
async def retry_job(job_id: int, db: Session = Depends(get_db)):
    """Resets a failed job to pending."""
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    job.status = "pending"
    job.error = None
    job.started_at = None
    job.completed_at = None
    db.commit()
    return {"status": "retrying", "job_id": job.id}
