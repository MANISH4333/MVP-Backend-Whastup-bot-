"""
Tenar Bot — Extraction Service (Pipeline Orchestrator)
Owner: Manish (Backend Lead)

Day 3 build: Wire all modules into a single process_message() function.

Full pipeline:
1. Parse incoming webhook payload → get message type + sender phone
2. Download media from WhatsApp (if PDF/image)
3. Upload raw file to blob (Sara's storage.py)
4. Call GPT-4o extractor (Manish's extractor.py)
5. Validate result (Vanshika's validation_service.py)
6. Format reply (Vanshika's formatter.py)
7. Send WhatsApp reply (Manish's whatsapp.py)
8. Log complete job JSON to blob (Sara's logging_service.py)
"""

import uuid
import logging
from datetime import datetime, timezone

logger = logging.getLogger(__name__)


async def process_message(payload: dict):
    """
    Full PI → extraction → reply pipeline.
    Called as a FastAPI BackgroundTask so webhook returns 200 immediately.
    """
    job_id = str(uuid.uuid4())
    start_time = datetime.now(timezone.utc)

    logger.info(f"[{job_id}] Starting extraction pipeline")

    # TODO (Day 3 — Manish):
    # 1. from app.whatsapp import get_message_type, download_media, send_text_message
    # 2. from app.extractor import extract_pi
    # 3. from app.formatter import format_reply
    # 4. from app.storage import upload_file, upload_job_json
    # 5. from app.services.validation_service import validate_extraction
    # 6. Wire all steps with proper error handling (see PRD Section 9)

    raise NotImplementedError("Day 3 — Manish")
