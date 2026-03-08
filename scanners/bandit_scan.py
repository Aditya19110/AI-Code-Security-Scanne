import tempfile
import os
import subprocess
import json
from typing import List
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.models.schemas import Vulnerability

class BanditScanner:
    """
    Bandit security scanner for Python code
    Detects common security issues in Python
    """
    
    def __init__(self):
        self.available = self._check_bandit_available()
    
    def _check_bandit_available(self) -> bool:
        """Check if Bandit is installed"""
        try:
            result = subprocess.run(
                ['bandit', '--version'],
                capture_output=True,
                text=True,
                timeout=5
            )
            return result.returncode == 0
        except (subprocess.SubprocessError, FileNotFoundError):
            print("⚠ Bandit not installed. Install with: pip install bandit")
            return False
    
    async def scan(self, code: str, filename: str) -> List[Vulnerability]:
        """
        Scan Python code using Bandit
        
        Args:
            code: Python source code
            filename: Name of the file
            
        Returns:
            List of vulnerabilities found by Bandit
        """
        if not self.available:
            return []
        
        vulnerabilities = []
        
        try:
            # Create temporary file
            with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as tmp:
                tmp.write(code)
                tmp_path = tmp.name
            
            # Run Bandit
            result = subprocess.run(
                ['bandit', '-f', 'json', tmp_path],
                capture_output=True,
                text=True,
                timeout=30
            )
            
            # Parse results
            if result.stdout:
                data = json.loads(result.stdout)
                
                for finding in data.get('results', []):
                    severity_map = {
                        'HIGH': 'high',
                        'MEDIUM': 'medium',
                        'LOW': 'low'
                    }
                    
                    severity = severity_map.get(finding.get('issue_severity', 'LOW'), 'low')
                    
                    vulnerabilities.append(Vulnerability(
                        type=finding.get('test_id', 'unknown'),
                        severity=severity,
                        line=finding.get('line_number', 0),
                        column=finding.get('col_offset'),
                        message=finding.get('issue_text', 'Security issue detected'),
                        description=finding.get('issue_text', ''),
                        suggestion=self._get_suggestion(finding.get('test_id', ''))
                    ))
            
            # Clean up
            os.unlink(tmp_path)
            
        except subprocess.TimeoutExpired:
            print("Bandit scan timed out")
        except json.JSONDecodeError:
            print("Error parsing Bandit output")
        except Exception as e:
            print(f"Bandit scan error: {e}")
        
        return vulnerabilities
    
    def _get_suggestion(self, test_id: str) -> str:
        """Get fix suggestion based on Bandit test ID"""
        suggestions = {
            'B201': 'Use xml.etree.ElementTree.parse with defusedxml or set security flags',
            'B301': 'Avoid using pickle. Use json or other safe serialization',
            'B302': 'Avoid marshal. Use safer serialization methods',
            'B303': 'Avoid using MD5 or SHA1. Use SHA256 or better',
            'B304': 'Avoid insecure ciphers. Use AES with proper mode',
            'B305': 'Avoid insecure cipher modes. Use authenticated encryption',
            'B306': 'Use secure temp file creation with appropriate permissions',
            'B307': 'Use eval() only with trusted input or avoid it entirely',
            'B308': 'Avoid using mark_safe. Properly escape user input',
            'B309': 'Use HTTPSConnection instead of HTTPConnection',
            'B310': 'Set verify=True in requests.get/post calls',
            'B311': 'Use secrets module for cryptographic randomness',
            'B312': 'Use secure SSL/TLS protocols (TLSv1.2 or higher)',
            'B313': 'Avoid insecure XML parsing. Use defusedxml',
            'B314': 'Use secure XML processing with defusedxml',
            'B315': 'Use secure XML processing methods',
            'B316': 'Use secure XML processing methods',
            'B317': 'Use secure XML processing methods',
            'B318': 'Use secure XML processing methods',
            'B319': 'Use secure XML processing methods',
            'B320': 'Use secure XML processing methods',
            'B321': 'Use secure FTP with encryption (FTPS or SFTP)',
            'B322': 'Validate input data properly',
            'B323': 'Avoid using unverified SSL/TLS',
            'B324': 'Use secure hash algorithms (SHA256 or better)',
            'B325': 'Use secure temp file creation',
            'B501': 'Use parameterized requests or validate certificates',
            'B502': 'Set verify=True in SSL contexts',
            'B503': 'Use secure SSL/TLS protocols',
            'B504': 'Use secure SSL/TLS protocols',
            'B505': 'Use secure cryptographic settings',
            'B506': 'Set shell=False in subprocess calls',
            'B601': 'Use parameterized queries to prevent injection',
            'B602': 'Set shell=False in subprocess calls',
            'B603': 'Avoid subprocess calls without input validation',
            'B604': 'Avoid shell=True in subprocess calls',
            'B605': 'Validate shell command arguments',
            'B606': 'Avoid starting processes without shell',
            'B607': 'Avoid partial executable paths',
            'B608': 'Use parameterized SQL queries',
            'B609': 'Use parameterized SQL queries'
        }
        
        return suggestions.get(test_id, 'Follow security best practices for this issue')
