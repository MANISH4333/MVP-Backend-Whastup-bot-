"""
Tenar Bot — WhatsApp Webhook Handler
Owner: Manish (Backend Lead)

Day 1: Routes scaffolded, signature verification stubbed.
Day 2: Full webhook implementation + signature verification + media download.
Day 3: Wire in background extraction task.
"""

import hashlib
import hmac
import logging

from fastapi import APIRouter, Request, HTTPException, BackgroundTasks
from fastapi.responses import PlainTextResponse

from app.config import settings

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/webhook", tags=["Webhook"])


def verify_signature(payload_body: bytes, signature_header: str) -> bool:
    """
    Verify X-Hub-Signature-256 from Meta.
    Prevents accepting fake webhook calls.
    Full implementation: Day 2
    """
    # TODO (Day 2 — Manish): implement HMAC-SHA256 check
    # expected = "sha256=" + hmac.new(secret, payload_body, hashlib.sha256).hexdigest()
    # return hmac.compare_digest(expected, signature_header)
    return True  # placeholder — remove on Day 2


@router.get("/whatsapp")
async def verify_webhook(request: Request):
    """
    WhatsApp webhook verification handshake.
    Meta sends GET with hub.challenge — we echo it back if token matches.
    """
    params = dict(request.query_params)
    mode = params.get("hub.mode")
    token = params.get("hub.verify_token")
    challenge = params.get("hub.challenge")

    if mode == "subscribe" and token == settings.WHATSAPP_VERIFY_TOKEN:
        logger.info("Webhook verified successfully")
        return PlainTextResponse(content=challenge)

    logger.warning("Webhook verification failed — token mismatch")
    raise HTTPException(status_code=403, detail="Verification failed")


@router.post("/whatsapp")
async def receive_message(request: Request, background_tasks: BackgroundTasks):
    """
    Receives incoming WhatsApp messages from Meta.
    Returns HTTP 200 IMMEDIATELY — processing runs in background via FastAPI BackgroundTasks.
    This satisfies Meta's 20-second webhook timeout requirement.
    """
    # Step 1: Verify signature (Day 2 — Manish)
    signature = request.headers.get("X-Hub-Signature-256", "")
    body = await request.body()

    if not verify_signature(body, signature):
        raise HTTPException(status_code=403, detail="Invalid signature")

    # Step 2: Parse payload
    try:
        payload = await request.json()
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid JSON payload")

    # Step 3: Kick off background processing (Day 3 — Manish)
    # TODO (Day 3): background_tasks.add_task(process_message, payload)
    logger.info("Webhook received — background processing placeholder")

    # Always return 200 immediately so Meta doesn't retry
    return {"status": "received"}
