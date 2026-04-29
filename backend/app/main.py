"""
Tenar WhatsApp Bot — FastAPI Application Entry Point
Owner: Manish (Backend Lead)
"""

from fastapi import FastAPI
from app.webhook import router as webhook_router
from app.config import settings

app = FastAPI(
    title="Tenar WhatsApp Bot",
    version="1.0.0",
    description="WhatsApp bot for Proforma Invoice field extraction",
    docs_url="/docs" if settings.ENVIRONMENT == "development" else None,
)

# Routers
app.include_router(webhook_router)


@app.get("/health", tags=["Health"])
async def health_check():
    """Health check endpoint — used by Azure App Service and CI."""
    return {
        "status": "ok",
        "version": "1.0.0",
        "environment": settings.ENVIRONMENT,
    }


# ── Internal endpoints (used by Streamlit dashboard) ──────────────────────────
# Full implementation: Day 5 (Manish)

@app.get("/jobs/today", tags=["Jobs"])
async def get_jobs_today():
    """Return list of today's jobs from blob storage."""
    # TODO (Day 5 — Manish): call storage.list_jobs_today()
    return {"jobs": [], "note": "Not implemented yet"}


@app.get("/jobs/{job_id}", tags=["Jobs"])
async def get_job(job_id: str):
    """Return a single job record by ID."""
    # TODO (Day 5 — Manish): call storage.get_job(job_id)
    return {"job_id": job_id, "note": "Not implemented yet"}


@app.post("/jobs/{job_id}/rerun", tags=["Jobs"])
async def rerun_job(job_id: str):
    """Re-run extraction for a job. Does NOT send a new WhatsApp message."""
    # TODO (Day 5 — Manish): re-call extractor, update blob record only
    return {"job_id": job_id, "note": "Not implemented yet"}
