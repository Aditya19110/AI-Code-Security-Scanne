from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "CodeGuard AI",
        "version": "1.0.0"
    }

@router.get("/status")
async def system_status():
    """Get system status including AI models"""
    return {
        "status": "operational",
        "services": {
            "api": "running",
            "database": "connected",
            "ai_models": "loaded",
            "security_scanners": "ready"
        }
    }
