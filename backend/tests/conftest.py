"""
Tenar Bot — Shared pytest fixtures
Owner: Vanshika (Backend Developer)

Provides reusable fixtures for all test modules:
- Minimal PIExtractionResult dicts for formatter tests
- Sample job records for logging tests
- FastAPI TestClient (shared)

asyncio_mode set to 'auto' to suppress pytest-asyncio deprecation warning.
"""

import pytest
from fastapi.testclient import TestClient

from app.main import app


# ── pytest-asyncio config ──────────────────────────────────────────────────────
# Suppresses: PytestDeprecationWarning asyncio_default_fixture_loop_scope unset
pytest_plugins = ("pytest_asyncio",)


# ── FastAPI test client ────────────────────────────────────────────────────────

@pytest.fixture(scope="module")
def client():
    """Shared FastAPI TestClient for all HTTP-level tests."""
    with TestClient(app) as c:
        yield c


# ── Sample extraction results ──────────────────────────────────────────────────

@pytest.fixture
def clean_extraction() -> dict:
    """
    A complete, fully-populated PIExtractionResult dict.
    All required fields present, no [REVIEW] markers.
    Used for: formatter happy-path tests, validation tests.
    """
    return {
        "exporter_name": "Global Textiles Pvt Ltd",
        "exporter_iec": "0512345678",
        "buyer_name": "Euro Fashion GmbH",
        "buyer_address": "Musterstraße 12, 10115 Berlin",
        "buyer_country": "Germany",
        "invoice_number": "GTL/2026/00123",
        "invoice_date": "25/04/2026",
        "product_description": "100% Cotton Woven Fabric, 60s count, plain weave",
        "hs_code": "52081100",
        "quantity": {"value": 5000.0, "unit": "MTR"},
        "unit_price": {"value": 2.50, "currency": "USD"},
        "total_invoice_value": {"value": 12500.0, "currency": "USD"},
        "incoterms": {"term": "FOB", "port": "Mumbai"},
    }


@pytest.fixture
def partial_extraction_with_review() -> dict:
    """
    A PIExtractionResult dict where low-confidence fields are [REVIEW].
    Used for: formatter [REVIEW] rendering tests, validation edge-case tests.
    """
    return {
        "exporter_name": "Spice Exports Ltd",
        "exporter_iec": None,                      # optional, not present in doc
        "buyer_name": "Dubai Trading Co",
        "buyer_address": "PO Box 5678, Dubai",
        "buyer_country": "United Arab Emirates",
        "invoice_number": "[REVIEW]",              # low confidence
        "invoice_date": "01/05/2026",
        "product_description": "Dry Red Chillies, Byadagi variety, machine cleaned",
        "hs_code": None,                           # optional, not found
        "quantity": {"value": 1000.0, "unit": "KGS"},
        "unit_price": {"value": 3.20, "currency": "USD"},
        "total_invoice_value": {"value": 3200.0, "currency": "USD"},
        "incoterms": {"term": "CIF", "port": "[REVIEW]"},  # low confidence
    }


@pytest.fixture
def minimal_text_extraction() -> dict:
    """
    A text-based PI extraction — all required fields present, minimal data.
    Used for: testing text-input path through formatter.
    """
    return {
        "exporter_name": "AutoParts India",
        "exporter_iec": None,
        "buyer_name": "Thai Motors Co Ltd",
        "buyer_address": "123 Industrial Zone, Bangkok",
        "buyer_country": "Thailand",
        "invoice_number": "API/TH/2026/007",
        "invoice_date": "28/04/2026",
        "product_description": "Brake pads, heavy duty, OEM grade",
        "hs_code": "87083000",
        "quantity": {"value": 200.0, "unit": "PCS"},
        "unit_price": {"value": 15.00, "currency": "USD"},
        "total_invoice_value": {"value": 3000.0, "currency": "USD"},
        "incoterms": {"term": "EXW", "port": "Chennai"},
    }
