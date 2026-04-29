"""
Tenar Bot — Azure Blob Storage Interface
Owner: Sara (Backend Developer)

Day 2 build:
- Upload raw media files → tenar-files/{YYYY-MM-DD}/{job_id}.{ext}
- Upload job JSON logs → tenar-jobs/{YYYY-MM-DD}/{job_id}.json
- Fetch job records for dashboard
- List today's jobs

No database — blob storage JSON files are the data layer for this sprint.
"""

# TODO (Day 2 — Sara): Full implementation using azure-storage-blob SDK


async def upload_file(job_id: str, file_bytes: bytes, ext: str) -> str:
    """
    Upload raw media file to blob storage.
    Path: tenar-files/{YYYY-MM-DD}/{job_id}.{ext}
    Returns blob URL.
    """
    # TODO (Day 2 — Sara)
    raise NotImplementedError("Day 2 — Sara")


async def upload_job_json(job_id: str, job_data: dict) -> str:
    """
    Upload job JSON record to blob storage.
    Path: tenar-jobs/{YYYY-MM-DD}/{job_id}.json
    Returns blob URL.
    """
    # TODO (Day 2 — Sara)
    raise NotImplementedError("Day 2 — Sara")


async def get_job(job_id: str) -> dict:
    """Fetch a single job record JSON from blob storage."""
    # TODO (Day 2 — Sara)
    raise NotImplementedError("Day 2 — Sara")


async def list_jobs_today() -> list[dict]:
    """List all job records from today's blob prefix."""
    # TODO (Day 2 — Sara)
    raise NotImplementedError("Day 2 — Sara")
