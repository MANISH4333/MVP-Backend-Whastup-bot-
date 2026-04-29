"""
Tenar Bot — Azure OpenAI Extraction Logic
Owner: Manish (Backend Lead)

Day 3 build:
- Load prompt from app/prompts/pi_extraction_v1.txt
- Call Azure OpenAI gpt-4o with response_format={"type": "json_schema"}
- Handle PDF / image / text inputs
- Return PIExtractionResult (Pydantic model)

IMPORTANT from PRD:
- Temperature MUST be 0.0 (deterministic, not creative)
- Max tokens: 1500
- Low confidence fields → return "[REVIEW]" not a guess
- Fallback: gpt-4o-mini if latency > 60s P50 over 30-min window
"""

import logging
from pathlib import Path

logger = logging.getLogger(__name__)

PROMPT_PATH = Path(__file__).parent / "prompts" / "pi_extraction_v1.txt"


def _load_prompt() -> str:
    """Load the locked extraction prompt from file."""
    return PROMPT_PATH.read_text(encoding="utf-8")


async def extract_fields_from_pdf(file_bytes: bytes) -> dict:
    """
    Extract PI fields from a PDF file.
    Passes PDF directly to gpt-4o (native PDF support as of 2025).
    """
    # TODO (Day 3 — Manish):
    # prompt = _load_prompt()
    # client = AzureOpenAI(...)
    # response = client.chat.completions.create(
    #     model=settings.AZURE_OPENAI_DEPLOYMENT,
    #     temperature=0.0,
    #     max_tokens=1500,
    #     response_format={"type": "json_schema", "json_schema": PI_JSON_SCHEMA},
    #     messages=[
    #         {"role": "system", "content": prompt},
    #         {"role": "user", "content": [{"type": "document", "data": base64(file_bytes)}]}
    #     ]
    # )
    raise NotImplementedError("Day 3 — Manish")


async def extract_fields_from_image(file_bytes: bytes, mime_type: str = "image/jpeg") -> dict:
    """
    Extract PI fields from a JPG/PNG image.
    Passes as image content part to gpt-4o.
    """
    # TODO (Day 3 — Manish): similar to PDF but image content part
    raise NotImplementedError("Day 3 — Manish")


async def extract_fields_from_text(text: str) -> dict:
    """
    Extract PI fields from plain text.
    System prompt frames it as a PI document.
    """
    # TODO (Day 3 — Manish): text-only path, no file attachment
    raise NotImplementedError("Day 3 — Manish")


async def extract_pi(file_bytes: bytes | None, file_type: str, text: str | None = None) -> dict:
    """
    Main extraction entrypoint — routes to correct extractor based on file type.
    file_type: "pdf" | "image" | "text"
    """
    if file_type == "pdf" and file_bytes:
        return await extract_fields_from_pdf(file_bytes)
    elif file_type == "image" and file_bytes:
        return await extract_fields_from_image(file_bytes)
    elif file_type == "text" and text:
        return await extract_fields_from_text(text)
    else:
        raise ValueError(f"Invalid file_type or missing content: {file_type}")
