"""
Tenar Bot — WhatsApp Reply Formatter
Owner: Vanshika (Backend Developer)

Day 4 build:
- Converts PIExtractionResult dict → formatted WhatsApp reply string
- Reply must be under 1024 characters (WhatsApp limit)
- [REVIEW] fields rendered as "[REVIEW — please verify]"
- Message starts with 🔵 emoji (do not remove — founder approved, per PRD)
"""

# TODO (Day 4 — Vanshika): Full implementation


def format_reply(extracted_fields: dict) -> str:
    """
    Format extracted PI fields into a WhatsApp reply message.

    Expected output format (from PRD section 5.4):
    🔵 PI extracted
    Exporter: ...
    IEC: ...
    Buyer: ...
    ...
    Reply YES if this looks right, or tell me what's wrong.
    """
    # TODO (Day 4 — Vanshika)
    raise NotImplementedError("Day 4 — Vanshika")
