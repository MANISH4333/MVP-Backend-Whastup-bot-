"""
Tenar Bot — Meta WhatsApp Cloud API Client
Owner: Manish (Backend Lead)

Day 2 build: Direct HTTP calls to Meta Graph API v18.0
No third-party wrapper — uses httpx directly per PRD spec.

API base: https://graph.facebook.com/v18.0/
"""

import logging
import httpx

from app.config import settings

logger = logging.getLogger(__name__)

GRAPH_API_BASE = f"https://graph.facebook.com/{settings.WHATSAPP_API_VERSION}"


async def send_text_message(to: str, message: str) -> str:
    """
    Send a WhatsApp text message via Meta Cloud API.
    Returns the WhatsApp message ID.

    Full implementation: Day 2 — Manish
    """
    # TODO (Day 2 — Manish):
    # url = f"{GRAPH_API_BASE}/{settings.WHATSAPP_PHONE_NUMBER_ID}/messages"
    # headers = {"Authorization": f"Bearer {settings.WHATSAPP_ACCESS_TOKEN}"}
    # payload = {
    #     "messaging_product": "whatsapp",
    #     "to": to,
    #     "type": "text",
    #     "text": {"body": message}
    # }
    # async with httpx.AsyncClient() as client:
    #     response = client.post(url, json=payload, headers=headers)
    #     response.raise_for_status()
    #     return response.json()["messages"][0]["id"]
    raise NotImplementedError("Day 2 — Manish")


async def download_media(media_id: str) -> tuple[bytes, str]:
    """
    Download media file from WhatsApp using media_id.
    Returns (file_bytes, mime_type).

    Step 1: GET media URL from graph API
    Step 2: GET actual file bytes from that URL

    Full implementation: Day 2 — Manish
    """
    # TODO (Day 2 — Manish)
    raise NotImplementedError("Day 2 — Manish")


async def get_message_type(payload: dict) -> str | None:
    """
    Parse incoming webhook payload and return message type.
    Returns: "document" | "image" | "text" | "unsupported"
    """
    # TODO (Day 2 — Manish): parse Meta webhook payload structure
    # entry → changes → value → messages[0] → type
    raise NotImplementedError("Day 2 — Manish")
