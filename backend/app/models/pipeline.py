"""Pipeline stage model."""
from sqlmodel import SQLModel, Field, Relationship
from typing import Optional
from datetime import datetime
from enum import Enum


class StageType(str, Enum):
    """Pipeline stage types."""
    NEW = "new"
    SELECTED = "selected"
    SCREENING = "screening"
    INTERVIEW = "interview"
    OFFER = "offer"


class PipelineStageBase(SQLModel):
    """Base pipeline stage model."""
    stage_type: StageType
    position: int  # Order in pipeline


class PipelineStage(PipelineStageBase, table=True):
    """Pipeline stage database model."""
    __tablename__ = "pipeline_stages"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    vacancy_id: int = Field(foreign_key="vacancies.id")
    candidate_id: Optional[int] = Field(default=None, foreign_key="candidates.id")
    
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow, sa_column_kwargs={"onupdate": datetime.utcnow})
    
    # Relationships
    vacancy: "Vacancy" = Relationship(back_populates="pipeline_stages")


class PipelineStageRead(PipelineStageBase):
    """Pipeline stage read schema."""
    id: int
    vacancy_id: int
    candidate_id: Optional[int]
    created_at: datetime
    updated_at: datetime


class PipelineMoveRequest(SQLModel):
    """Request to move candidate in pipeline."""
    candidate_id: int
    from_stage: StageType
    to_stage: StageType

