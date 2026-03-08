from pydantic import BaseModel, Field
from typing import List, Optional, Dict
from datetime import datetime

class AnalysisRequest(BaseModel):
    code: str
    language: Optional[str] = None
    filename: Optional[str] = None

class Vulnerability(BaseModel):
    type: str
    severity: str  # "critical", "high", "medium", "low"
    line: int
    column: Optional[int] = None
    message: str
    description: str
    suggestion: str
    fixed_code: Optional[str] = None

class Bug(BaseModel):
    type: str
    severity: str
    line: int
    message: str
    suggestion: str

class CodeMetrics(BaseModel):
    lines_of_code: int
    complexity: float
    maintainability_index: float
    security_score: int  # 0-100

class AIInsight(BaseModel):
    category: str  # "security", "performance", "best_practices", "style"
    message: str
    priority: str  # "high", "medium", "low"
    suggested_code: Optional[str] = None

class AnalysisResponse(BaseModel):
    filename: str
    language: str
    vulnerabilities: List[Vulnerability] = []
    bugs: List[Bug] = []
    metrics: CodeMetrics
    ai_insights: List[AIInsight] = []
    security_score: int
    overall_status: str  # "safe", "warning", "critical"
    analyzed_at: datetime = Field(default_factory=datetime.now)

class ScanResult(BaseModel):
    scan_id: str
    repository: str
    branch: str
    files_scanned: int
    total_issues: int
    critical_issues: int
    high_issues: int
    medium_issues: int
    low_issues: int
    security_score: int
    status: str
    created_at: datetime = Field(default_factory=datetime.now)
