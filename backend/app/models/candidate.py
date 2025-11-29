"""Candidate and Resume models."""
from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from datetime import datetime
from enum import Enum
try:
    from pgvector.sqlalchemy import Vector
except ImportError:
    # Fallback for development
    from sqlalchemy import Column, ARRAY, Float
    Vector = None


class CandidateStatus(str, Enum):
    """Candidate status in pipeline."""
    NEW = "new"
    SELECTED = "selected"
    SCREENING = "screening"
    INTERVIEW = "interview"
    OFFER = "offer"
    REJECTED = "rejected"


class CandidateBase(SQLModel):
    """Base candidate model."""
    full_name: str
    email: Optional[str] = None
    phone: Optional[str] = None
    status: CandidateStatus = CandidateStatus.NEW
    notes: Optional[str] = None


class Candidate(CandidateBase, table=True):
    """Candidate database model."""
    __tablename__ = "candidates"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    vacancy_id: int = Field(foreign_key="vacancies.id")
    
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow, sa_column_kwargs={"onupdate": datetime.utcnow})
    
    # Relationships
    vacancy: "Vacancy" = Relationship(back_populates="candidates")
    resume: Optional["Resume"] = Relationship(back_populates="candidate", sa_relationship_kwargs={"uselist": False})
    match_scores: List["MatchScore"] = Relationship(back_populates="candidate")


class CandidateCreate(SQLModel):
    """Candidate creation schema."""
    full_name: str
    email: Optional[str] = None
    phone: Optional[str] = None
    vacancy_id: int


class CandidateRead(CandidateBase):
    """Candidate read schema."""
    id: int
    vacancy_id: int
    created_at: datetime
    updated_at: datetime


class CandidateUpdate(SQLModel):
    """Candidate update schema."""
    full_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    status: Optional[CandidateStatus] = None
    notes: Optional[str] = None


class ResumeBase(SQLModel):
    """Base resume model."""
    file_path: str
    file_name: str
    file_type: str  # pdf, docx
    raw_text: Optional[str] = None
    structured_data: Optional[str] = None  # JSON string
    skills: Optional[str] = None  # JSON string
    experience: Optional[str] = None  # JSON string
    education: Optional[str] = None  # JSON string
    summary: Optional[str] = None
    ai_summary: Optional[str] = None
    processing_status: str = "pending"  # pending, processing, completed, failed


class Resume(ResumeBase, table=True):
    """Resume database model."""
    __tablename__ = "resumes"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    candidate_id: int = Field(foreign_key="candidates.id", unique=True)
    
    # Vector embedding for similarity search (1536 dimensions for OpenAI embeddings)
    # Note: This will be properly configured with pgvector extension
    embedding: Optional[str] = None  # Will store as JSON array or use proper Vector type when pgvector is set up
    
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow, sa_column_kwargs={"onupdate": datetime.utcnow})
    
    # Relationships
    candidate: Candidate = Relationship(back_populates="resume")


class ResumeRead(ResumeBase):
    """Resume read schema."""
    id: int
    candidate_id: int
    created_at: datetime
    updated_at: datetime


class MatchScoreBase(SQLModel):
    """Base match score model."""
    score: float = Field(ge=0, le=100)
    strengths: Optional[str] = None  # JSON string
    weaknesses: Optional[str] = None  # JSON string
    analysis: Optional[str] = None


class MatchScore(MatchScoreBase, table=True):
    """Match score database model."""
    __tablename__ = "match_scores"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    candidate_id: int = Field(foreign_key="candidates.id")
    vacancy_id: int = Field(foreign_key="vacancies.id")
    
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow, sa_column_kwargs={"onupdate": datetime.utcnow})
    
    # Relationships
    candidate: Candidate = Relationship(back_populates="match_scores")
    vacancy: "Vacancy" = Relationship()


class MatchScoreRead(MatchScoreBase):
    """Match score read schema."""
    id: int
    candidate_id: int
    vacancy_id: int
    created_at: datetime
    updated_at: datetime

