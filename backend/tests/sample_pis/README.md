# Tenar Bot — Sample Proforma Invoices for Testing

## Purpose

This folder contains **synthetic** Proforma Invoice (PI) files used in unit and
integration tests for the extraction pipeline.

## ⚠️ Critical Rule — PRD Section 10.2

> **Never commit real customer PI documents here.**

All files in this folder must be **synthetic** (made-up data).  
Real PIs contain commercially sensitive trade data (IEC numbers, exporter/buyer
names, invoice values). Committing them would be a security and privacy violation.

## Files to add (Day 3 — Vanshika + Manish)

The following files need to be created before integration tests run.
Use realistic-looking but entirely fictional company names, addresses, and values.

| Filename | Type | Notes |
|----------|------|-------|
| `garments_export_clean.pdf` | PDF | Clean, machine-generated PI — all 13 fields present |
| `shrimp_export_handwritten.jpg` | Image (JPG) | Photo of handwritten PI — some fields may need [REVIEW] |
| `auto_parts_textbody.txt` | Plain text | CHA typed out fields manually |
| `electronics_partial.pdf` | PDF | Missing optional fields (IEC, HS code) |
| `spices_image_low_quality.jpg` | Image (JPG) | Low-res scan — tests [REVIEW] behaviour |
| `textiles_all_fields.pdf` | PDF | All 13 fields present and clear |
| `chemicals_cif_terms.pdf` | PDF | CIF incoterms — tests incoterms extraction |
| `machinery_eur_currency.pdf` | PDF | EUR currency — tests non-USD unit_price |
| `food_products_no_hs.pdf` | PDF | No HS code present — must return null, not a guess |
| `handicrafts_ambiguous.jpg` | Image | Deliberately ambiguous — tests [REVIEW] across multiple fields |

Minimum **10 files** required for the integration test gate (PRD Section 12.2).

## PRD Extraction Accuracy Target

Per PRD Section 12.2:
> For each sample PI: assert that **≥ 10 of 13 fields** extract correctly.
> Assert that low-confidence fields return `[REVIEW]` not garbage.

This test runs in CI on every PR to `develop`. It is the **merge gate**.
