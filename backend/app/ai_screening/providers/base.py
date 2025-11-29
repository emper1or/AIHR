"""Base AI provider interface."""
from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional


class BaseAIProvider(ABC):
    """Base class for AI providers."""
    
    @abstractmethod
    async def extract_resume_data(self, resume_text: str) -> Dict[str, Any]:
        """Extract structured data from resume text."""
        pass
    
    @abstractmethod
    async def generate_embedding(self, text: str) -> List[float]:
        """Generate embedding vector for text."""
        pass
    
    @abstractmethod
    async def calculate_match_score(
        self,
        resume_text: str,
        vacancy_description: str,
        vacancy_requirements: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Calculate match score between resume and vacancy."""
        pass
    
    @abstractmethod
    async def generate_vacancy_description(
        self,
        title: str,
        requirements: Optional[str] = None,
        skills: Optional[str] = None,
    ) -> str:
        """Generate vacancy description using AI."""
        pass
    
    @abstractmethod
    async def generate_ai_summary(self, resume_text: str) -> str:
        """Generate AI summary of resume."""
        pass

