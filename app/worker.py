import asyncio
import logging
from datetime import datetime
from .database import SessionLocal
from .models import Job
from .paperless import paperless_client
from .vision import vision_client
from .config import settings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("worker")

async def process_job(job_id: int):
    """Processes a single job."""
    db = SessionLocal()
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        db.close()
        return

    try:
        job.status = "processing"
        job.started_at = datetime.utcnow()
        db.commit()

        logger.info(f"Processing document {job.document_id} (Job {job.id})")

        # 1. Fetch thumbnail
        image_b64 = await paperless_client.get_thumbnail(job.document_id)

        # 2. Process with Vision AI
        result = await vision_client.process_image(image_b64)
        job.result = result

        # 3. Update Paperless
        await paperless_client.update_document(job.document_id, result)

        job.status = "done"
        job.completed_at = datetime.utcnow()
        logger.info(f"Finished document {job.document_id} (Job {job.id})")

    except Exception as e:
        logger.error(f"Failed to process document {job.document_id}: {str(e)}")
        job.status = "failed"
        job.error = str(e)
        job.completed_at = datetime.utcnow()
    
    finally:
        db.commit()
        db.close()

async def worker_loop():
    """Main worker loop that polls for pending jobs."""
    logger.info("Worker started")
    while True:
        db = SessionLocal()
        try:
            # Get pending jobs
            pending_jobs = (
                db.query(Job)
                .filter(Job.status == "pending")
                .order_by(Job.created_at.asc())
                .limit(settings.WORKER_CONCURRENCY)
                .all()
            )

            if pending_jobs:
                # Run jobs in parallel up to concurrency limit
                tasks = [process_job(job.id) for job in pending_jobs]
                await asyncio.gather(*tasks)
            else:
                await asyncio.sleep(settings.POLL_INTERVAL)
        except Exception as e:
            logger.error(f"Worker loop error: {e}")
            await asyncio.sleep(settings.POLL_INTERVAL)
        finally:
            db.close()

def start_worker():
    """Helper to start the worker loop in the background."""
    return asyncio.create_task(worker_loop())
