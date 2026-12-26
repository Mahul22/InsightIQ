from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.routes.analysis import router as analysis_router

app = FastAPI(
    title="InsightIQ API",
    description="AI-powered autonomous CSV analysis platform",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_origin],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

app.include_router(analysis_router)

@app.get("/")
def root():
    return {"name": "InsightIQ API", "status": "running"}

@app.get("/health")
def health():
    return {"status": "healthy"}
