import sys
import os
from typing import List, Dict

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

# Lazy imports - only load when needed
# from ai_engine.vulnerability_model import VulnerabilityDetector
# from ai_engine.code_embedding import CodeEmbedding
# from ai_engine.explanation_engine import ExplanationEngine
from scanners.bandit_scan import BanditScanner
from scanners.semgrep_scan import SemgrepScanner
from backend.models.schemas import (
    AnalysisResponse, Vulnerability, Bug, CodeMetrics, AIInsight
)

class CodeAnalyzer:
    """Main code analysis orchestrator"""
    
    def __init__(self):
        # Lazy initialization - models loaded only when needed
        self._vuln_detector = None
        self._code_embedding = None
        self._explanation_engine = None
        self.bandit_scanner = BanditScanner()
        self.semgrep_scanner = SemgrepScanner()
    
    @property
    def vuln_detector(self):
        """Lazy load vulnerability detector"""
        if self._vuln_detector is None:
            from ai_engine.vulnerability_model import VulnerabilityDetector
            self._vuln_detector = VulnerabilityDetector()
        return self._vuln_detector
    
    @property
    def code_embedding(self):
        """Lazy load code embedding"""
        if self._code_embedding is None:
            from ai_engine.code_embedding import CodeEmbedding
            self._code_embedding = CodeEmbedding()
        return self._code_embedding
    
    @property
    def explanation_engine(self):
        """Lazy load explanation engine"""
        if self._explanation_engine is None:
            from ai_engine.explanation_engine import ExplanationEngine
            self._explanation_engine = ExplanationEngine()
        return self._explanation_engine
    
    async def analyze(self, code: str, filename: str, language: str) -> AnalysisResponse:
        """
        Perform comprehensive code analysis
        
        Args:
            code: Source code to analyze
            filename: Name of the file
            language: Programming language
            
        Returns:
            AnalysisResponse with all findings
        """
        
        # 1. Run static security scanners
        vulnerabilities = []
        
        if language in ['py', 'python']:
            bandit_results = await self.bandit_scanner.scan(code, filename)
            vulnerabilities.extend(bandit_results)
        
        # Run Semgrep for multiple languages
        semgrep_results = await self.semgrep_scanner.scan(code, filename, language)
        vulnerabilities.extend(semgrep_results)
        
        # 2. Run AI-based vulnerability detection
        ai_vulns = await self.vuln_detector.detect(code, language)
        vulnerabilities.extend(ai_vulns)
        
        # 3. Detect bugs and code quality issues
        bugs = await self._detect_bugs(code, language)
        
        # 4. Calculate code metrics
        metrics = await self._calculate_metrics(code, language)
        
        # 5. Get AI insights and explanations
        ai_insights = await self.explanation_engine.generate_insights(
            code=code,
            vulnerabilities=vulnerabilities,
            bugs=bugs,
            language=language
        )
        
        # 6. Calculate overall security score
        security_score = self._calculate_security_score(vulnerabilities, bugs, metrics)
        
        # 7. Determine overall status
        overall_status = self._determine_status(vulnerabilities, security_score)
        
        return AnalysisResponse(
            filename=filename,
            language=language,
            vulnerabilities=vulnerabilities,
            bugs=bugs,
            metrics=metrics,
            ai_insights=ai_insights,
            security_score=security_score,
            overall_status=overall_status
        )
    
    async def _detect_bugs(self, code: str, language: str) -> List[Bug]:
        """Detect common bugs in code"""
        bugs = []
        
        # Simple pattern matching for common bugs
        lines = code.split('\n')
        
        for i, line in enumerate(lines, 1):
            # Check for common issues
            if 'eval(' in line:
                bugs.append(Bug(
                    type="unsafe_eval",
                    severity="high",
                    line=i,
                    message="Use of eval() is dangerous",
                    suggestion="Avoid using eval(). Use safer alternatives like ast.literal_eval() or json.loads()"
                ))
            
            if language in ['py', 'python'] and 'except:' in line:
                bugs.append(Bug(
                    type="bare_except",
                    severity="medium",
                    line=i,
                    message="Bare except clause catches all exceptions",
                    suggestion="Catch specific exceptions instead of using bare except"
                ))
        
        return bugs
    
    async def _calculate_metrics(self, code: str, language: str) -> CodeMetrics:
        """Calculate code quality metrics"""
        lines = code.split('\n')
        loc = len([line for line in lines if line.strip() and not line.strip().startswith('#')])
        
        # Simple complexity calculation (can be enhanced with radon or lizard)
        complexity = min(10.0, loc / 10.0)  # Simplified
        
        # Maintainability index (simplified calculation)
        maintainability = max(0.0, 100.0 - complexity * 5)
        
        return CodeMetrics(
            lines_of_code=loc,
            complexity=round(complexity, 2),
            maintainability_index=round(maintainability, 2),
            security_score=0  # Will be calculated later
        )
    
    def _calculate_security_score(
        self, 
        vulnerabilities: List[Vulnerability], 
        bugs: List[Bug],
        metrics: CodeMetrics
    ) -> int:
        """Calculate overall security score (0-100)"""
        score = 100
        
        # Deduct points for vulnerabilities
        for vuln in vulnerabilities:
            if vuln.severity == "critical":
                score -= 25
            elif vuln.severity == "high":
                score -= 15
            elif vuln.severity == "medium":
                score -= 10
            else:
                score -= 5
        
        # Deduct points for bugs
        for bug in bugs:
            if bug.severity == "high":
                score -= 10
            elif bug.severity == "medium":
                score -= 5
            else:
                score -= 3
        
        return max(0, min(100, score))
    
    def _determine_status(self, vulnerabilities: List[Vulnerability], security_score: int) -> str:
        """Determine overall security status"""
        critical_count = sum(1 for v in vulnerabilities if v.severity == "critical")
        
        if critical_count > 0 or security_score < 40:
            return "critical"
        elif security_score < 70:
            return "warning"
        else:
            return "safe"
