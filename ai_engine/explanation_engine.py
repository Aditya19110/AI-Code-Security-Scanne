import os
from typing import List, Dict, Optional
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.models.schemas import Vulnerability, Bug, AIInsight

class ExplanationEngine:
    """
    Generate AI-powered explanations and suggestions using LLMs
    Supports OpenAI GPT, Anthropic Claude, and local models
    """
    
    def __init__(self):
        self.openai_available = False
        self.anthropic_available = False
        
        # Try to initialize OpenAI
        try:
            import openai
            api_key = os.getenv('OPENAI_API_KEY')
            if api_key:
                openai.api_key = api_key
                self.openai_client = openai
                self.openai_available = True
                print("✓ OpenAI client initialized")
        except:
            pass
        
        # Try to initialize Anthropic
        try:
            from anthropic import Anthropic
            api_key = os.getenv('ANTHROPIC_API_KEY')
            if api_key:
                self.anthropic_client = Anthropic(api_key=api_key)
                self.anthropic_available = True
                print("✓ Anthropic client initialized")
        except:
            pass
    
    async def generate_insights(
        self,
        code: str,
        vulnerabilities: List[Vulnerability],
        bugs: List[Bug],
        language: str
    ) -> List[AIInsight]:
        """
        Generate AI-powered insights about code quality and security
        
        Args:
            code: Source code
            vulnerabilities: List of detected vulnerabilities
            bugs: List of detected bugs
            language: Programming language
            
        Returns:
            List of AI insights
        """
        insights = []
        
        # Generate insights based on findings
        if self.openai_available:
            ai_insights = await self._generate_with_openai(code, vulnerabilities, bugs, language)
            insights.extend(ai_insights)
        elif self.anthropic_available:
            ai_insights = await self._generate_with_anthropic(code, vulnerabilities, bugs, language)
            insights.extend(ai_insights)
        else:
            # Fallback to rule-based insights
            insights.extend(self._generate_fallback_insights(code, vulnerabilities, bugs))
        
        return insights
    
    async def _generate_with_openai(
        self,
        code: str,
        vulnerabilities: List[Vulnerability],
        bugs: List[Bug],
        language: str
    ) -> List[AIInsight]:
        """Generate insights using OpenAI GPT"""
        insights = []
        
        try:
            # Prepare context
            context = self._prepare_context(code, vulnerabilities, bugs, language)
            
            # Call OpenAI API
            response = self.openai_client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert code security and quality analyst. Provide concise, actionable insights about code security and best practices."
                    },
                    {
                        "role": "user",
                        "content": context
                    }
                ],
                temperature=0.3,
                max_tokens=500
            )
            
            # Parse response
            analysis = response.choices[0].message.content
            insights.append(AIInsight(
                category="ai_analysis",
                message=analysis,
                priority="high"
            ))
            
        except Exception as e:
            print(f"OpenAI API error: {e}")
        
        return insights
    
    async def _generate_with_anthropic(
        self,
        code: str,
        vulnerabilities: List[Vulnerability],
        bugs: List[Bug],
        language: str
    ) -> List[AIInsight]:
        """Generate insights using Anthropic Claude"""
        insights = []
        
        try:
            context = self._prepare_context(code, vulnerabilities, bugs, language)
            
            response = self.anthropic_client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=500,
                messages=[
                    {
                        "role": "user",
                        "content": context
                    }
                ]
            )
            
            analysis = response.content[0].text
            insights.append(AIInsight(
                category="ai_analysis",
                message=analysis,
                priority="high"
            ))
            
        except Exception as e:
            print(f"Anthropic API error: {e}")
        
        return insights
    
    def _prepare_context(
        self,
        code: str,
        vulnerabilities: List[Vulnerability],
        bugs: List[Bug],
        language: str
    ) -> str:
        """Prepare context for LLM"""
        vuln_summary = f"\nVulnerabilities found: {len(vulnerabilities)}" if vulnerabilities else ""
        bug_summary = f"\nBugs found: {len(bugs)}" if bugs else ""
        
        context = f"""Analyze this {language} code for security and quality issues.

Code:
```{language}
{code[:1000]}  # Truncate for API limits
```
{vuln_summary}{bug_summary}

Provide:
1. Overall code quality assessment
2. Security concerns
3. Best practice recommendations
4. Performance considerations

Keep it concise and actionable."""
        
        return context
    
    def _generate_fallback_insights(
        self,
        code: str,
        vulnerabilities: List[Vulnerability],
        bugs: List[Bug]
    ) -> List[AIInsight]:
        """Generate rule-based insights when LLM is not available"""
        insights = []
        
        # General insights based on findings
        if vulnerabilities:
            critical_count = sum(1 for v in vulnerabilities if v.severity == "critical")
            if critical_count > 0:
                insights.append(AIInsight(
                    category="security",
                    message=f"⚠️ {critical_count} critical security vulnerabilities detected. Immediate action required.",
                    priority="high"
                ))
        
        if bugs:
            insights.append(AIInsight(
                category="quality",
                message=f"Found {len(bugs)} code quality issues. Review and fix to improve maintainability.",
                priority="medium"
            ))
        
        # Code structure insights
        lines = code.split('\n')
        if len(lines) > 300:
            insights.append(AIInsight(
                category="best_practices",
                message="Consider breaking down large files into smaller, more manageable modules.",
                priority="low"
            ))
        
        # Check for comments
        comment_lines = sum(1 for line in lines if line.strip().startswith('#') or line.strip().startswith('//'))
        if len(lines) > 50 and comment_lines < len(lines) * 0.1:
            insights.append(AIInsight(
                category="best_practices",
                message="Add more comments to improve code documentation and maintainability.",
                priority="low"
            ))
        
        return insights
    
    async def explain_vulnerability(self, vulnerability: Vulnerability) -> str:
        """Generate detailed explanation for a specific vulnerability"""
        if self.openai_available:
            try:
                response = self.openai_client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {
                            "role": "system",
                            "content": "Explain security vulnerabilities in clear, educational terms."
                        },
                        {
                            "role": "user",
                            "content": f"Explain this security issue:\nType: {vulnerability.type}\nMessage: {vulnerability.message}\nProvide: 1) What it is, 2) Why it's dangerous, 3) How to fix it"
                        }
                    ],
                    temperature=0.3,
                    max_tokens=300
                )
                return response.choices[0].message.content
            except:
                pass
        
        return vulnerability.description
    
    async def suggest_fix(self, code: str, vulnerability: Vulnerability) -> Optional[str]:
        """Generate a code fix suggestion"""
        if vulnerability.fixed_code:
            return vulnerability.fixed_code
        
        if self.openai_available:
            try:
                response = self.openai_client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {
                            "role": "system",
                            "content": "You are a code security expert. Provide secure code fixes."
                        },
                        {
                            "role": "user",
                            "content": f"Fix this security issue:\n\nOriginal code:\n{code}\n\nIssue: {vulnerability.message}\nType: {vulnerability.type}\n\nProvide only the fixed code."
                        }
                    ],
                    temperature=0.2,
                    max_tokens=200
                )
                return response.choices[0].message.content
            except:
                pass
        
        return None
