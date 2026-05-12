from fastapi import APIRouter, Request, Depends
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Job

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

@router.get("/")
async def dashboard(request: Request, db: Session = Depends(get_db)):
    """Main dashboard page."""
    jobs = db.query(Job).order_by(Job.created_at.desc()).limit(50).all()
    return templates.TemplateResponse(
        "dashboard.html", 
        {"request": request, "jobs": jobs}
    )

@router.get("/partials/jobs")
async def get_jobs_partial(request: Request, db: Session = Depends(get_db)):
    """Partial jobs list for HTMX updates."""
    jobs = db.query(Job).order_by(Job.created_at.desc()).limit(50).all()
    return templates.TemplateResponse(
        "partials/jobs_list.html", 
        {"request": request, "jobs": jobs}
    )
