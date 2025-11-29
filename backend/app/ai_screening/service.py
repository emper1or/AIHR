"""AI screening service."""
from typing import Dict, Any, Optional
import json

from app.core.config import settings
from app.ai_screening.providers.base import BaseAIProvider
from app.ai_screening.providers.mock import MockAIProvider


class AIScreeningService:
    """Service for AI-powered resume screening."""
    
    def __init__(self):
        """Initialize AI provider based on configuration."""
        self.provider: BaseAIProvider = self._get_provider()
    
    def _get_provider(self) -> BaseAIProvider:
        """Get AI provider based on configuration."""
        provider_name = settings.AI_PROVIDER.lower()
        
        if provider_name == "mock":
            return MockAIProvider()
        elif provider_name == "openai":
            # Import OpenAI provider when needed
            from app.ai_screening.providers.openai import OpenAIProvider
            return OpenAIProvider()
        else:
            # Default to mock
            return MockAIProvider()
    
    async def extract_resume_data(self, resume_text: str) -> Dict[str, Any]:
        """Extract structured data from resume."""
        return await self.provider.extract_resume_data(resume_text)
    
    async def generate_embedding(self, text: str) -> list[float]:
        """Generate embedding vector for text."""
        return await self.provider.generate_embedding(text)
    
    async def calculate_match_score(
        self,
        resume_text: str,
        vacancy_description: str,
        vacancy_requirements: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Calculate match score between resume and vacancy."""
        return await self.provider.calculate_match_score(
            resume_text,
            vacancy_description,
            vacancy_requirements,
        )
    
    async def generate_vacancy_description(
        self,
        title: str,
        requirements: Optional[str] = None,
        skills: Optional[str] = None,
    ) -> str:
        """Generate vacancy description using AI."""
        return await self.provider.generate_vacancy_description(
            title,
            requirements,
            skills,
        )
    
    async def generate_ai_summary(self, resume_text: str) -> str:
        """Generate AI summary of resume."""
        return await self.provider.generate_ai_summary(resume_text)

