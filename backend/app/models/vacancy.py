"""Vacancy model."""
from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from datetime import datetime


class VacancyBase(SQLModel):
    """Base vacancy model."""
    title: str
    description: Optional[str] = None
    requirements: Optional[str] = None
    skills: Optional[str] = None  # JSON string or comma-separated
    location: Optional[str] = None
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None
    is_active: bool = True


class Vacancy(VacancyBase, table=True):
    """Vacancy database model."""
    __tablename__ = "vacancies"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    created_by: int = Field(foreign_key="users.id")
    
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow, sa_column_kwargs={"onupdate": datetime.utcnow})
    
    # Relationships
    created_by_user: "User" = Relationship(back_populates="vacancies")
    candidates: List["Candidate"] = Relationship(back_populates="vacancy")
    pipeline_stages: List["PipelineStage"] = Relationship(back_populates="vacancy")


class VacancyCreate(SQLModel):
    """Vacancy creation schema."""
    title: str
    description: Optional[str] = None
    requirements: Optional[str] = None
    skills: Optional[str] = None
    location: Optional[str] = None
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None


class VacancyRead(VacancyBase):
    """Vacancy read schema."""
    id: int
    created_by: int
    created_at: datetime
    updated_at: datetime


class VacancyUpdate(SQLModel):
    """Vacancy update schema."""
    title: Optional[str] = None
    description: Optional[str] = None
    requirements: Optional[str] = None
    skills: Optional[str] = None
    location: Optional[str] = None
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None
    is_active: Optional[bool] = None


class VacancyGenerateRequest(SQLModel):
    """Request for AI generation of vacancy description."""
    title: str
    requirements: Optional[str] = None
    skills: Optional[str] = None

