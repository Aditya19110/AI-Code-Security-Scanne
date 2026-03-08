import os
import tempfile
import shutil
from typing import Dict, List
from github import Github
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from backend.services.code_analyzer import CodeAnalyzer
from backend.models.schemas import ScanResult

class GitHubScanner:
    """GitHub repository scanner"""
    
    def __init__(self):
        self.analyzer = CodeAnalyzer()
        github_token = os.getenv('GITHUB_TOKEN')
        self.github = Github(github_token) if github_token else None
    
    async def scan_repository(self, repo_url: str, branch: str = "main") -> ScanResult:
        """
        Scan a GitHub repository
        
        Args:
            repo_url: GitHub repository URL
            branch: Branch to scan
            
        Returns:
            ScanResult with aggregated findings
        """
        import uuid
        
        scan_id = str(uuid.uuid4())
        
        # Parse repository owner and name from URL
        # Example: https://github.com/owner/repo
        parts = repo_url.rstrip('/').split('/')
        repo_name = f"{parts[-2]}/{parts[-1]}"
        
        # TODO: Clone repository and scan files
        # For now, return mock data
        
        return ScanResult(
            scan_id=scan_id,
            repository=repo_name,
            branch=branch,
            files_scanned=0,
            total_issues=0,
            critical_issues=0,
            high_issues=0,
            medium_issues=0,
            low_issues=0,
            security_score=100,
            status="completed"
        )
    
    async def _scan_files_in_directory(self, directory: str) -> Dict:
        """Scan all code files in a directory"""
        results = {
            "files_scanned": 0,
            "vulnerabilities": [],
            "bugs": []
        }
        
        code_extensions = {'.py', '.js', '.ts', '.java', '.cpp', '.c', '.go', '.rs', '.php'}
        
        for root, dirs, files in os.walk(directory):
            # Skip common directories
            dirs[:] = [d for d in dirs if d not in {'.git', 'node_modules', '__pycache__', 'venv'}]
            
            for file in files:
                ext = os.path.splitext(file)[1]
                if ext in code_extensions:
                    file_path = os.path.join(root, file)
                    try:
                        with open(file_path, 'r', encoding='utf-8') as f:
                            code = f.read()
                        
                        # Analyze file
                        analysis = await self.analyzer.analyze(
                            code=code,
                            filename=file,
                            language=ext[1:]  # Remove the dot
                        )
                        
                        results["files_scanned"] += 1
                        results["vulnerabilities"].extend(analysis.vulnerabilities)
                        results["bugs"].extend(analysis.bugs)
                        
                    except Exception as e:
                        print(f"Error scanning {file_path}: {e}")
                        continue
        
        return results
