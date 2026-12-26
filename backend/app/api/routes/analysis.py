import io
import uuid
import pandas as pd
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.core.config import settings
from app.analytics.profiler import profile_dataframe, build_charts
from app.services.gemini_service import generate_report

router = APIRouter(prefix="/api", tags=["analysis"])
# Demo-only in-memory session store. Replace with controlled persistent storage for production.
SESSIONS: dict[str, dict] = {}

@router.post("/upload")
async def upload_csv(file: UploadFile = File(...)):
    if not file.filename or not file.filename.lower().endswith(".csv"):
        raise HTTPException(status_code=400, detail="Please upload a .csv file.")

    content = await file.read()
    max_bytes = settings.max_upload_mb * 1024 * 1024
    if len(content) > max_bytes:
        raise HTTPException(status_code=413, detail=f"File exceeds {settings.max_upload_mb} MB limit.")
    if not content:
        raise HTTPException(status_code=400, detail="The uploaded file is empty.")

    try:
        df = pd.read_csv(io.BytesIO(content), low_memory=False)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Could not parse CSV: {exc}") from exc

    if df.empty or len(df.columns) == 0:
        raise HTTPException(status_code=400, detail="CSV contains no usable data.")

    session_id = str(uuid.uuid4())
    profile = profile_dataframe(df, file.filename)
    charts = build_charts(df)
    SESSIONS[session_id] = {"dataframe": df, "profile": profile, "charts": charts}

    return {
        "session_id": session_id,
        "profile": profile,
        "charts": charts,
    }

@router.post("/analyze/{session_id}")
async def analyze_dataset(session_id: str):
    session = SESSIONS.get(session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Analysis session not found. Upload the CSV again.")

    report = generate_report(session["profile"])
    return {"session_id": session_id, "report": report}
