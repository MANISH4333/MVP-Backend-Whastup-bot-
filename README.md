# Tenar WhatsApp Bot

WhatsApp bot that ingests a Proforma Invoice (PDF/image/text) from a CHA and returns structured fields for Shipping Bill filing.

## Team

| Name | Role |
|------|------|
| Monish Gowda | Team Lead / Coordinator |
| Manish | Backend Lead (Core Architecture) |
| Sara | Backend (Storage & Data) |
| Vanshika | Backend (Testing & Reliability) |
| Hitha | Frontend Lead (Dashboard) |
| Puneeth | Frontend (Integration) |
| Reshma | Frontend (QA Support) |

## Repo Structure

```
tenar-bot/
  backend/    ← Python/FastAPI (Manish, Sara, Vanshika)
  frontend/   ← Streamlit Dashboard (Hitha, Puneeth, Reshma)
  infra/      ← Azure Bicep (Monish)
  .github/    ← CI/CD Workflows (Monish)
```

## Quick Start (Local Dev)

```bash
cd backend
cp ../.env.example .env        # fill in your values
pip install -r requirements.txt
uvicorn app.main:app --reload
# → http://localhost:8000/health
# → http://localhost:8000/docs  (dev only)
```

## Running Tests

```bash
cd backend
pytest tests/ -v
```

## Branch Strategy

- `main` — protected, production-ready only
- `develop` — integration branch
- `feature/manish-*` — Manish's features
- `feature/sara-*` — Sara's features
- `feature/vanshika-*` — Vanshika's features
- `feature/hitha-*` — Hitha's features
- `feature/puneeth-*` — Puneeth's features

All PRs go through Monish for review before merging to `develop`.

## Sprint

27 April → 10 May 2026 | Production target: 4 May 2026
