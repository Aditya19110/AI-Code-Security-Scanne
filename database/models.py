from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime, JSON, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import os

# Database configuration
DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///./codeguard.db')

# Create engine
engine = create_engine(DATABASE_URL, echo=False)

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for models
Base = declarative_base()

class AnalysisRecord(Base):
    """Store code analysis results"""
    __tablename__ = "analysis_records"
    
    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String(255), nullable=False)
    language = Column(String(50))
    code_hash = Column(String(64), index=True)  # SHA256 hash of code
    
    # Results
    vulnerabilities = Column(JSON)  # List of vulnerabilities
    bugs = Column(JSON)  # List of bugs
    metrics = Column(JSON)  # Code metrics
    ai_insights = Column(JSON)  # AI insights
    
    # Scores
    security_score = Column(Integer)
    overall_status = Column(String(20))  # safe, warning, critical
    
    # Metadata
    created_at = Column(DateTime, default=datetime.now)
    user_id = Column(String(100), nullable=True)  # Optional user tracking

class RepositoryScan(Base):
    """Store repository scan results"""
    __tablename__ = "repository_scans"
    
    id = Column(Integer, primary_key=True, index=True)
    scan_id = Column(String(36), unique=True, index=True)  # UUID
    
    # Repository info
    repository_url = Column(String(500), nullable=False)
    branch = Column(String(100), default="main")
    
    # Results
    files_scanned = Column(Integer, default=0)
    total_issues = Column(Integer, default=0)
    critical_issues = Column(Integer, default=0)
    high_issues = Column(Integer, default=0)
    medium_issues = Column(Integer, default=0)
    low_issues = Column(Integer, default=0)
    
    # Score
    security_score = Column(Integer)
    
    # Status
    status = Column(String(20))  # pending, scanning, completed, failed
    
    # Detailed results (JSON)
    detailed_results = Column(JSON)
    
    # Metadata
    created_at = Column(DateTime, default=datetime.now)
    completed_at = Column(DateTime, nullable=True)
    user_id = Column(String(100), nullable=True)

class VulnerabilityPattern(Base):
    """Store known vulnerability patterns for ML training"""
    __tablename__ = "vulnerability_patterns"
    
    id = Column(Integer, primary_key=True, index=True)
    
    # Pattern info
    pattern_type = Column(String(100), nullable=False)
    severity = Column(String(20))  # critical, high, medium, low
    language = Column(String(50))
    
    # Pattern data
    code_pattern = Column(Text)
    description = Column(Text)
    fix_suggestion = Column(Text)
    
    # ML features
    embedding_vector = Column(JSON)  # Code embedding for similarity search
    
    # Metadata
    created_at = Column(DateTime, default=datetime.now)
    is_active = Column(Integer, default=1)

class UserFeedback(Base):
    """Store user feedback on analysis results"""
    __tablename__ = "user_feedback"
    
    id = Column(Integer, primary_key=True, index=True)
    
    # Reference to analysis
    analysis_id = Column(Integer)
    vulnerability_type = Column(String(100))
    
    # Feedback
    is_false_positive = Column(Integer, default=0)  # Boolean
    is_helpful = Column(Integer, default=0)  # Boolean
    comment = Column(Text, nullable=True)
    
    # Metadata
    created_at = Column(DateTime, default=datetime.now)
    user_id = Column(String(100), nullable=True)

def init_db():
    """Initialize the database"""
    Base.metadata.create_all(bind=engine)
    print("✓ Database tables created successfully")

def get_db():
    """Get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
