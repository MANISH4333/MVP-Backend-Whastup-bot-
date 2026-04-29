"""
Tenar Bot — Pydantic v2 Data Models & Schemas
Owner: Vanshika (Backend Developer)

Day 3 build: Full schema validation for all 13 PI fields.
Day 1: Core models scaffolded by Manish for team reference.

PRD field spec: Section 5.2
"""

from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum


# ── Enums ──────────────────────────────────────────────────────────────────────

class FileType(str, Enum):
    PDF = "pdf"
    IMAGE = "image"
    TEXT = "text"


# ── Sub-field models ───────────────────────────────────────────────────────────

class QuantityField(BaseModel):
    value: float
    unit: str                       # e.g. "KGS", "PCS", "MT"


class MoneyField(BaseModel):
    value: float
    currency: str                   # ISO 4217 e.g. "USD", "EUR"


class IncotermsField(BaseModel):
    term: str                       # e.g. "FOB", "CIF", "EXW"
    port: str                       # e.g. "Mumbai", "Chennai"


# ── Main extraction result ─────────────────────────────────────────────────────

class PIExtractionResult(BaseModel):
    """
    Structured output from GPT-4o extraction.
    Any field with < 80% model confidence must be returned as "[REVIEW]"
    Optional fields return None if not present in the document.
    """
    exporter_name: str
    exporter_iec: Optional[str] = None          # 10 digits or null
    buyer_name: str
    buyer_address: str
    buyer_country: str                          # ISO country name
    invoice_number: str
    invoice_date: str                           # DD/MM/YYYY
    product_description: str = Field(max_length=200)
    hs_code: Optional[str] = None              # digits only or null
    quantity: QuantityField
    unit_price: MoneyField
    total_invoice_value: MoneyField
    incoterms: IncotermsField


# ── Job record (stored in blob storage) ───────────────────────────────────────

class JobRecord(BaseModel):
    """Full job log written to tenar-jobs/{date}/{job_id}.json"""
    job_id: str
    timestamp: str                              # ISO 8601
    cha_phone: str
    file_type: FileType
    raw_file_blob_url: Optional[str] = None
    extracted_fields: Optional[dict] = None
    sent_reply: Optional[str] = None
    cha_reply: Optional[str] = None
    latency_seconds: Optional[float] = None
    model_version: str = "gpt-4o"
    extraction_error: Optional[str] = None
