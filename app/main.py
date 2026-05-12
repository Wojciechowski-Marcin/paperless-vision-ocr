from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from .database import engine, Base
from .worker import start_worker
from .routers import webhook, dashboard, api

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Create tables and start worker
    Base.metadata.create_all(bind=engine)
    worker_task = start_worker()
    yield
    # Shutdown: Cancel worker
    worker_task.cancel()
    try:
        await worker_task
    except Exception:
        pass

app = FastAPI(title="Paperless Vision OCR", lifespan=lifespan)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Include routers
app.include_router(webhook.router, tags=["webhook"])
app.include_router(api.router, prefix="/api", tags=["api"])
app.include_router(dashboard.router, tags=["dashboard"])
