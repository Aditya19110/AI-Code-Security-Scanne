import tempfile
import os
import subprocess
import json
from typing import List
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.models.schemas import Vulnerability

class SemgrepScanner:
    """
    Semgrep security scanner
    Supports multiple languages and security rules
    """
    
    def __init__(self):
        self.available = self._check_semgrep_available()
        self.language_extensions = {
            'py': 'python',
            'python': 'python',
            'js': 'javascript',
            'javascript': 'javascript',
            'ts': 'typescript',
            'typescript': 'typescript',
            'java': 'java',
            'go': 'go',
            'rb': 'ruby',
            'ruby': 'ruby',
            'php': 'php',
            'c': 'c',
            'cpp': 'cpp',
            'cs': 'csharp',
            'rs': 'rust'
        }
    
    def _check_semgrep_available(self) -> bool:
        """Check if Semgrep is installed"""
        try:
            result = subprocess.run(
                ['semgrep', '--version'],
                capture_output=True,
                text=True,
                timeout=5
            )
            return result.returncode == 0
        except (subprocess.SubprocessError, FileNotFoundError):
            print("⚠ Semgrep not installed. Install with: pip install semgrep")
            return False
    
    async def scan(self, code: str, filename: str, language: str) -> List[Vulnerability]:
        """
        Scan code using Semgrep
        
        Args:
            code: Source code
            filename: Name of the file
            language: Programming language
            
        Returns:
            List of vulnerabilities found by Semgrep
        """
        if not self.available:
            return []
        
        # Map language to supported language
        lang = self.language_extensions.get(language.lower(), language.lower())
        
        vulnerabilities = []
        
        try:
            # Determine file extension
            ext = self._get_extension(language)
            
            # Create temporary file with appropriate extension
            with tempfile.NamedTemporaryFile(
                mode='w',
                suffix=ext,
                delete=False
            ) as tmp:
                tmp.write(code)
                tmp_path = tmp.name
            
            # Run Semgrep with security rules
            # Using 'auto' config for automatic rule selection
            result = subprocess.run(
                [
                    'semgrep',
                    '--config=auto',
                    '--json',
                    '--quiet',
                    tmp_path
                ],
                capture_output=True,
                text=True,
                timeout=60
            )
            
            # Parse results
            if result.stdout:
                try:
                    data = json.loads(result.stdout)
                    
                    for finding in data.get('results', []):
                        severity_map = {
                            'ERROR': 'high',
                            'WARNING': 'medium',
                            'INFO': 'low'
                        }
                        
                        severity = severity_map.get(
                            finding.get('extra', {}).get('severity', 'INFO'),
                            'medium'
                        )
                        
                        # Extract location info
                        start = finding.get('start', {})
                        line = start.get('line', 0)
                        col = start.get('col', 0)
                        
                        # Get check details
                        check_id = finding.get('check_id', 'unknown')
                        message = finding.get('extra', {}).get('message', 'Security issue detected')
                        
                        vulnerabilities.append(Vulnerability(
                            type=check_id,
                            severity=severity,
                            line=line,
                            column=col,
                            message=message,
                            description=message,
                            suggestion=self._get_suggestion(check_id, finding)
                        ))
                
                except json.JSONDecodeError as e:
                    print(f"Error parsing Semgrep output: {e}")
            
            # Clean up
            os.unlink(tmp_path)
            
        except subprocess.TimeoutExpired:
            print("Semgrep scan timed out")
        except Exception as e:
            print(f"Semgrep scan error: {e}")
        
        return vulnerabilities
    
    def _get_extension(self, language: str) -> str:
        """Get file extension for language"""
        ext_map = {
            'python': '.py',
            'py': '.py',
            'javascript': '.js',
            'js': '.js',
            'typescript': '.ts',
            'ts': '.ts',
            'java': '.java',
            'go': '.go',
            'ruby': '.rb',
            'rb': '.rb',
            'php': '.php',
            'c': '.c',
            'cpp': '.cpp',
            'csharp': '.cs',
            'cs': '.cs',
            'rust': '.rs',
            'rs': '.rs'
        }
        return ext_map.get(language.lower(), '.txt')
    
    def _get_suggestion(self, check_id: str, finding: dict) -> str:
        """Generate fix suggestion based on Semgrep finding"""
        # Try to get fix from finding metadata
        extra = finding.get('extra', {})
        fix = extra.get('fix')
        
        if fix:
            return f"Suggested fix: {fix}"
        
        # Generic suggestions based on check patterns
        if 'sql-injection' in check_id.lower():
            return 'Use parameterized queries or prepared statements'
        elif 'xss' in check_id.lower() or 'cross-site-scripting' in check_id.lower():
            return 'Sanitize user input before rendering in HTML'
        elif 'command-injection' in check_id.lower():
            return 'Avoid using shell commands with user input. Use subprocess with argument lists'
        elif 'path-traversal' in check_id.lower():
            return 'Validate and sanitize file paths. Use os.path.basename()'
        elif 'hardcoded' in check_id.lower():
            return 'Use environment variables or secure credential storage'
        elif 'crypto' in check_id.lower():
            return 'Use secure cryptographic algorithms (AES-256, SHA-256 or better)'
        elif 'deserial' in check_id.lower():
            return 'Avoid deserializing untrusted data. Use safe serialization formats like JSON'
        else:
            return 'Review and fix according to security best practices'
    
    def scan_with_custom_rules(
        self,
        code: str,
        filename: str,
        rules_path: str
    ) -> List[Vulnerability]:
        """
        Scan with custom Semgrep rules
        
        Args:
            code: Source code
            filename: File name
            rules_path: Path to custom rules file or directory
            
        Returns:
            List of vulnerabilities
        """
        # TODO: Implement custom rules scanning
        pass
