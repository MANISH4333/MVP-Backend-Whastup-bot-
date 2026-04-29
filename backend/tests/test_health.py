"""
Tenar Bot — Tests: Health & Webhook Verification
Owner: Manish (Day 1) | Extended by Vanshika (Days 3-6)
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


# ── Health ─────────────────────────────────────────────────────────────────────

def test_health_returns_200():
    response = client.get("/health")
    assert response.status_code == 200


def test_health_returns_correct_body():
    response = client.get("/health")
    data = response.json()
    assert data["status"] == "ok"
    assert data["version"] == "1.0.0"
    assert "environment" in data


# ── Webhook verification ───────────────────────────────────────────────────────

def test_webhook_verify_missing_challenge_returns_403():
    response = client.get("/webhook/whatsapp")
    assert response.status_code == 403


def test_webhook_verify_wrong_token_returns_403():
    response = client.get(
        "/webhook/whatsapp",
        params={
            "hub.mode": "subscribe",
            "hub.challenge": "abc123",
            "hub.verify_token": "wrong_token",
        },
    )
    assert response.status_code == 403


def test_webhook_verify_correct_token_echoes_challenge():
    response = client.get(
        "/webhook/whatsapp",
        params={
            "hub.mode": "subscribe",
            "hub.challenge": "test_challenge_999",
            "hub.verify_token": "dummy_verify_token",  # matches config default
        },
    )
    assert response.status_code == 200
    assert response.text == "test_challenge_999"


# ── Webhook POST ───────────────────────────────────────────────────────────────

def test_webhook_post_returns_200_immediately():
    """Webhook must always return 200 fast — Meta retries on anything else."""
    response = client.post(
        "/webhook/whatsapp",
        json={"entry": []},
    )
    assert response.status_code == 200
    assert response.json()["status"] == "received"
