from fastapi import APIRouter, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse
from typing import List
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from backend.services.code_analyzer import CodeAnalyzer
from backend.models.schemas import AnalysisRequest, AnalysisResponse

router = APIRouter()
analyzer = CodeAnalyzer()

@router.post("/upload", response_model=AnalysisResponse)
async def analyze_code(file: UploadFile = File(...)):
    """
    Upload and analyze a code file
    
    Returns:
    - Vulnerabilities detected
    - Bug analysis
    - Code quality metrics
    - AI-powered suggestions
    """
    try:
        # Read file content
        content = await file.read()
        code = content.decode('utf-8')
        
        # Get file extension
        file_extension = file.filename.split('.')[-1] if '.' in file.filename else ''
        
        # Analyze code
        result = await analyzer.analyze(
            code=code,
            filename=file.filename,
            language=file_extension
        )
        
        return result
        
    except UnicodeDecodeError:
        raise HTTPException(status_code=400, detail="File must be valid text/code file")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

@router.post("/text", response_model=AnalysisResponse)
async def analyze_text(request: AnalysisRequest):
    """
    Analyze code from text input
    
    Request body:
    - code: The code to analyze
    - language: Programming language (optional)
    - filename: Virtual filename (optional)
    """
    try:
        result = await analyzer.analyze(
            code=request.code,
            filename=request.filename or "code.txt",
            language=request.language or "unknown"
        )
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

@router.get("/history")
async def get_analysis_history(limit: int = 10, offset: int = 0):
    """Get analysis history"""
    # TODO: Implement database query
    return {
        "total": 0,
        "limit": limit,
        "offset": offset,
        "results": []
    }
