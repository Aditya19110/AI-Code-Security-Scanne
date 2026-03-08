from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from typing import List, Optional
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.routes import analysis, github, health
from backend.services.code_analyzer import CodeAnalyzer
from database.models import init_db

app = FastAPI(
    title="CodeGuard AI",
    description="AI-powered code review and vulnerability detection system",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],  # React dev servers
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize database on startup
@app.on_event("startup")
async def startup_event():
    """Initialize database and load AI models"""
    init_db()
    print("✓ Database initialized")
    print("✓ CodeGuard AI is ready!")

# Include routers
app.include_router(health.router, prefix="/api", tags=["Health"])
app.include_router(analysis.router, prefix="/api/analysis", tags=["Analysis"])
app.include_router(github.router, prefix="/api/github", tags=["GitHub"])

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to CodeGuard AI - Code Review & Vulnerability Detection System",
        "version": "1.0.0",
        "docs": "/docs"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
