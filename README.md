# TestApp — Simple E-Commerce Portal (Mono Repo)

## Tech
- Backend: FastAPI + SQLAlchemy + SQLite
- Frontend: React + Vite + TypeScript

---

## 1) How to run (local)

### Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate     # mac/linux
 .venv\Scripts\activate      # windows PowerShell

pip install -r requirements.txt
cp .env.example .env          # optional
uvicorn app.main:app --reload --port 8000
