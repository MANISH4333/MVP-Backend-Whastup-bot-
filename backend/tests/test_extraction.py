"""
Tenar Bot — Tests: PI Field Extraction
Owner: Vanshika (Backend Developer)

Tests for app/services/validation_service.py and app/extractor.py
(PRD Sections 5.2, 5.3, 12.1, 12.2).

Day 1: Structure + TODOs scaffolded.
Day 3: validation_service tests implemented (validate_extraction).
Day 3+: Integration tests against live extractor (requires Azure OpenAI creds).

PRD rules this test suite enforces:
- [REVIEW] returned for any field with < 80% confidence (never a guess)
- null returned for missing optional fields (never hallucinated)
- All 13 fields present in the output schema
- ≥ 10 of 13 fields correct across 10+ sample PIs (integration gate)
"""

import pytest

# from app.services.validation_service import validate_extraction  # uncomment Day 3
# from app.extractor import extract_pi                             # uncomment Day 3


# ── validate_extraction() — unit tests ────────────────────────────────────────
# These test your validation_service.py layer, NOT the LLM.
# They run fast and require no Azure credentials.

# TODO (Day 3 — Vanshika): implement these tests

def test_validate_extraction_accepts_valid_output(clean_extraction):
    """Valid LLM output passes validation without raising."""
    # result = validate_extraction(clean_extraction)
    # assert result is not None
    pytest.skip("Day 3 — Vanshika: implement validate_extraction()")


def test_validate_extraction_returns_pydantic_model(clean_extraction):
    """validate_extraction() should return a PIExtractionResult or dict."""
    # result = validate_extraction(clean_extraction)
    # assert "exporter_name" in result
    pytest.skip("Day 3 — Vanshika: implement validate_extraction()")


def test_validate_extraction_rejects_missing_required_field():
    """Missing required field (e.g. buyer_name) must raise ValidationError."""
    # incomplete = {"exporter_name": "Test Co"}  # missing most required fields
    # with pytest.raises(Exception):
    #     validate_extraction(incomplete)
    pytest.skip("Day 3 — Vanshika: implement validate_extraction()")


def test_validate_extraction_allows_none_for_optional_iec(clean_extraction):
    """exporter_iec is optional — None must be accepted."""
    # extraction = {**clean_extraction, "exporter_iec": None}
    # result = validate_extraction(extraction)
    # assert result["exporter_iec"] is None
    pytest.skip("Day 3 — Vanshika: implement validate_extraction()")


def test_validate_extraction_allows_none_for_optional_hs_code(clean_extraction):
    """hs_code is optional — None must be accepted (PRD Section 5.2)."""
    # extraction = {**clean_extraction, "hs_code": None}
    # result = validate_extraction(extraction)
    # assert result["hs_code"] is None
    pytest.skip("Day 3 — Vanshika: implement validate_extraction()")


def test_validate_extraction_rejects_iec_wrong_format():
    """exporter_iec must be 10 digits when present — not arbitrary string."""
    # invalid = {**clean_extraction, "exporter_iec": "INVALID_IEC"}
    # with pytest.raises(Exception):
    #     validate_extraction(invalid)
    pytest.skip("Day 3 — Vanshika: implement validate_extraction()")


def test_validate_extraction_review_marker_passes_through(partial_extraction_with_review):
    """[REVIEW] string in a field must pass validation — it's a valid value."""
    # result = validate_extraction(partial_extraction_with_review)
    # assert result["invoice_number"] == "[REVIEW]"
    pytest.skip("Day 3 — Vanshika: implement validate_extraction()")


def test_validate_extraction_rejects_empty_required_string(clean_extraction):
    """Required string fields must not be empty strings."""
    # extraction = {**clean_extraction, "exporter_name": ""}
    # with pytest.raises(Exception):
    #     validate_extraction(extraction)
    pytest.skip("Day 3 — Vanshika: implement validate_extraction()")


# ── Integration tests — requires Azure OpenAI credentials ─────────────────────
# These call the LIVE extractor against sample PIs.
# Marked with @pytest.mark.integration — skipped in CI unless flag set.
# PRD Section 12.2: ≥ 10 of 13 fields must extract correctly per PI.

# TODO (Day 3 — Vanshika + Manish): implement after extractor.py is live

@pytest.mark.integration
def test_extract_clean_pdf_pi():
    """
    Extract from a clean PDF PI.
    Sample: tests/sample_pis/garments_export_clean.pdf (synthetic)
    Assert: ≥ 10 of 13 fields correct.
    """
    pytest.skip("Day 3 — Requires Azure OpenAI + sample_pis populated")


@pytest.mark.integration
def test_extract_image_pi():
    """
    Extract from a JPG image of a handwritten PI.
    Sample: tests/sample_pis/shrimp_export_handwritten.jpg (synthetic)
    Assert: ≥ 10 of 13 fields correct.
    """
    pytest.skip("Day 3 — Requires Azure OpenAI + sample_pis populated")


@pytest.mark.integration
def test_extract_text_pi():
    """
    Extract from a plain-text PI body.
    Sample: tests/sample_pis/auto_parts_textbody.txt (synthetic)
    Assert: ≥ 10 of 13 fields correct.
    """
    pytest.skip("Day 3 — Requires Azure OpenAI + sample_pis populated")


@pytest.mark.integration
def test_low_confidence_fields_return_review_not_guess():
    """
    For a deliberately ambiguous PI, low-confidence fields must be [REVIEW].
    Not a hallucinated value — [REVIEW] or null only.
    PRD Section 5.2: 'A wrong HS code is worse than no HS code.'
    """
    pytest.skip("Day 3 — Requires Azure OpenAI + ambiguous sample PI")
