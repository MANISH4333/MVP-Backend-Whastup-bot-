"""
Tenar Bot — Tests: Webhook (Extended)
Owner: Vanshika (Backend Developer)

Extends Manish's basic webhook tests (test_health.py) with:
- Signature verification logic tests (Day 2, after Manish implements HMAC)
- Payload parsing edge cases
- Unsupported message type handling

Day 1: Structure + TODOs scaffolded.
Day 2: Error handler tests implemented (Vanshika's Day 2 task).
Day 3: Full payload + background task tests.

PRD rules this test suite enforces:
- Webhook always returns 200 immediately (Meta retries on anything else)
- Invalid signature → 403
- Malformed JSON → 400
- Unsupported message types get correct static reply (PRD Section 5.1)
"""

import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


# ── Signature verification ─────────────────────────────────────────────────────
# TODO (Day 2 — Vanshika): implement after Manish completes HMAC in webhook.py

def test_webhook_post_invalid_signature_returns_403():
    """
    Once HMAC signature verification is live (Day 2), a bad signature
    must return 403 and NOT process the payload.
    """
    pytest.skip("Day 2 — depends on Manish implementing verify_signature()")


def test_webhook_post_valid_signature_returns_200():
    """
    A properly signed payload with correct HMAC must return 200.
    """
    pytest.skip("Day 2 — depends on Manish implementing verify_signature()")


# ── Payload parsing ────────────────────────────────────────────────────────────

def test_webhook_post_malformed_json_returns_400():
    """Malformed request body must return 400, not 500."""
    response = client.post(
        "/webhook/whatsapp",
        content=b"not-valid-json",
        headers={"Content-Type": "application/json"},
    )
    assert response.status_code == 400


def test_webhook_post_empty_entry_returns_200():
    """Empty entry list is a valid Meta ping — must return 200 immediately."""
    response = client.post(
        "/webhook/whatsapp",
        json={"object": "whatsapp_business_account", "entry": []},
    )
    assert response.status_code == 200
    assert response.json()["status"] == "received"


# ── Unsupported message types ──────────────────────────────────────────────────
# TODO (Day 3 — Vanshika): implement after Manish wires process_message()

def test_webhook_audio_message_triggers_unsupported_reply():
    """
    Audio messages must trigger the static unsupported-type reply.
    PRD Section 5.1: 'I can only process Proforma Invoices as PDF, image, or text.'
    """
    pytest.skip("Day 3 — depends on Manish wiring process_message() background task")


def test_webhook_video_message_triggers_unsupported_reply():
    """Video messages — same as audio, unsupported type reply."""
    pytest.skip("Day 3 — depends on Manish wiring process_message() background task")


# ── Help message trigger ───────────────────────────────────────────────────────

def test_webhook_short_text_triggers_help_message():
    """
    Text under 30 chars with no invoice keywords → hardcoded help message.
    PRD Section 5.1: 'Forward me a Proforma Invoice...'
    Uses simple regex check, not LLM.
    """
    pytest.skip("Day 3 — depends on Manish wiring process_message() background task")
