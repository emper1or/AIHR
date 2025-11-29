"""Mock AI provider for development."""
import random
from typing import Dict, Any, List, Optional

from app.ai_screening.providers.base import BaseAIProvider


class MockAIProvider(BaseAIProvider):
    """Mock AI provider for development and testing."""
    
    async def extract_resume_data(self, resume_text: str) -> Dict[str, Any]:
        """Extract structured data from resume text (mock)."""
        # Mock extraction
        lines = resume_text.split("\n")[:10]
        
        return {
            "name": lines[0].strip() if lines else "John Doe",
            "email": "john.doe@example.com",
            "phone": "+1234567890",
            "skills": ["Python", "FastAPI", "PostgreSQL", "Docker"],
            "experience": [
                {
                    "title": "Software Engineer",
                    "company": "Tech Corp",
                    "duration": "2 years",
                    "description": "Developed web applications",
                }
            ],
            "education": [
                {
                    "degree": "Bachelor of Science",
                    "field": "Computer Science",
                    "institution": "University",
                }
            ],
            "summary": "Experienced software engineer with expertise in web development.",
        }
    
    async def generate_embedding(self, text: str) -> List[float]:
        """Generate mock embedding vector."""
        # Return mock 1536-dimensional vector (OpenAI embedding size)
        return [random.random() for _ in range(1536)]
    
    async def calculate_match_score(
        self,
        resume_text: str,
        vacancy_description: str,
        vacancy_requirements: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Calculate mock match score."""
        # Mock score calculation
        base_score = random.uniform(60, 95)
        
        return {
            "score": round(base_score, 2),
            "strengths": [
                "Strong technical background",
                "Relevant experience",
                "Good skill match",
            ],
            "weaknesses": [
                "Limited experience in specific domain",
            ],
            "analysis": "Candidate shows strong potential with relevant skills and experience.",
        }
    
    async def generate_vacancy_description(
        self,
        title: str,
        requirements: Optional[str] = None,
        skills: Optional[str] = None,
    ) -> str:
        """Generate mock vacancy description."""
        description = f"We are looking for a {title} to join our team.\n\n"
        
        if requirements:
            description += f"Requirements:\n{requirements}\n\n"
        
        if skills:
            description += f"Required skills: {skills}\n\n"
        
        description += "We offer competitive salary and benefits package."
        
        return description
    
    async def generate_ai_summary(self, resume_text: str) -> str:
        """Generate mock AI summary."""
        return (
            "• Experienced professional with strong technical background\n"
            "• Proven track record in software development\n"
            "• Excellent problem-solving and communication skills\n"
            "• Quick learner with ability to adapt to new technologies\n"
            "• Team player with leadership potential"
        )

