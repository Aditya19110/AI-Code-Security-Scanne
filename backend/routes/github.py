from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from backend.services.github_scanner import GitHubScanner

router = APIRouter()
scanner = GitHubScanner()

class RepoRequest(BaseModel):
    repo_url: str
    branch: str = "main"

@router.post("/scan-repo")
async def scan_repository(request: RepoRequest):
    """
    Scan a GitHub repository for vulnerabilities
    
    Request body:
    - repo_url: GitHub repository URL
    - branch: Branch to scan (default: main)
    """
    try:
        result = await scanner.scan_repository(
            repo_url=request.repo_url,
            branch=request.branch
        )
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Repository scan failed: {str(e)}")

@router.get("/scan-status/{scan_id}")
async def get_scan_status(scan_id: str):
    """Get the status of a repository scan"""
    # TODO: Implement scan status tracking
    return {
        "scan_id": scan_id,
        "status": "completed",
        "progress": 100
    }
