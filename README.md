# Syd Field Analyzer MVP

## Backend
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8000

## Frontend
cd frontend
npm install
cp .env.local.example .env.local
npm run dev

Frontend: http://localhost:3000
Backend: http://localhost:8000

## Tests
cd backend
pytest -q
