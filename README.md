# InsightIQ — AI Data Analyst

A React + FastAPI application based on the uploaded Colab notebook.

## Current starter capabilities
- CSV upload through React
- Dataset profiling with Pandas
- Missing-value and duplicate analysis
- Numerical and categorical summaries
- Interactive Plotly chart specifications
- Gemini-generated analytical report (backend only)
- API health endpoint

## Prerequisites
- Python 3.11+
- Node.js 20+
- A Gemini API key

## Backend setup (PowerShell)
```powershell
cd backend
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
# Edit .env and add your NEW Gemini API key
uvicorn app.main:app --reload --port 8000
```

## Frontend setup (second terminal)
```powershell
cd frontend
npm install
Copy-Item .env.example .env
npm run dev
```

Open http://localhost:5173. API docs: http://localhost:8000/docs.

## Security
- Never put Gemini credentials in frontend files or variables beginning with `VITE_`.
- `backend/.env` and `frontend/.env` are ignored by Git.
- Uploaded files are held in backend memory for this starter and are not persisted.
- Do not upload sensitive or regulated data to a public demo.
- This starter limits CSV size and validates file extension, but production deployment needs stronger isolation, authentication, quotas, and storage lifecycle controls.

## Important design note
Gemini interprets a compact Python-generated profile. Python computes the metrics. The starter does not execute arbitrary model-generated code. The next milestone is a controlled tool registry for iterative, agent-selected analyses.
