# AI SEO Drafts

Web app to generate and manage SEO article drafts using topic discovery and AI, with Google Drive export.

## Tech
- Backend: FastAPI, SQLAlchemy, SQLite
- Frontend: React + Vite + Tailwind
- Integrations: Ubersuggest (RapidAPI), OpenAI, Google Drive (service account)
- Auth: Google (debug email fallback)
- Deployment: Docker + Docker Compose

## Quick Start (Docker)
1. Copy ENV.EXAMPLE to .env and set keys.
2. Run:
```bash
docker compose up --build
```
- Backend: http://localhost:8000
- Frontend: http://localhost:5173

## Local Dev
Backend:
```bash
python -m venv .venv && .venv/Scripts/activate  # Windows PowerShell
pip install -r backend/requirements.txt
uvicorn app.main:app --reload
```

Frontend:
```bash
cd frontend
npm install
npm run dev
```

## Configuration (.env)
- ENVIRONMENT=development
- FRONTEND_ORIGIN=http://localhost:5173
- DATABASE_URL=sqlite:///./data.db
- GOOGLE_OAUTH_CLIENT_ID=, GOOGLE_OAUTH_CLIENT_SECRET=
- DEBUG_AUTH=true (for email-only login)
- OPENAI_API_KEY= (optional; fallback template used if missing)
- UBERSUGGEST_API_KEY=, UBERSUGGEST_API_HOST=ubersuggest-keyword-research.p.rapidapi.com
- GOOGLE_SERVICE_ACCOUNT_JSON= (path or inline JSON)
- MAX_DRAFTS_PER_DAY=10
- VITE_API_URL=http://localhost:8000

## API Overview
- /auth/google: POST email -> token
- /projects: GET, POST
- /topics/{project_id}: GET
- /topics/generate: POST { project_id, seed_keyword }
- /drafts/{project_id}: GET
- /drafts/generate: POST { topic_id, tone, audience, word_count }
- /drafts/item/{draft_id}: GET
- /upload/{draft_id}: POST

## Seed Project
On first run, creates `Offplan Market` with key `offplan-market`.

## Notes
- Google Drive and OpenAI calls are stubbed for local dev. Replace with real implementations.
- Add real Google OAuth if needed; current debug flow accepts email to create a user.
