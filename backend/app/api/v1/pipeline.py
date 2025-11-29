"""Pipeline endpoints."""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from typing import List

from app.core.dependencies import get_db, get_current_active_user
from app.models.user import User
from app.models.vacancy import Vacancy
from app.models.pipeline import PipelineStage, PipelineStageRead, PipelineMoveRequest, StageType
from app.models.candidate import Candidate, CandidateStatus

router = APIRouter()


@router.get("/{vacancy_id}", response_model=List[PipelineStageRead])
async def get_pipeline(
    vacancy_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Get pipeline stages for a vacancy."""
    vacancy = db.get(Vacancy, vacancy_id)
    if not vacancy:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vacancy not found",
        )
    
    # Get all candidates for this vacancy grouped by stage
    statement = select(Candidate).where(Candidate.vacancy_id == vacancy_id)
    candidates = db.exec(statement).all()
    
    # Create pipeline stages with candidates
    stages = []
    stage_types = [StageType.NEW, StageType.SELECTED, StageType.SCREENING, StageType.INTERVIEW, StageType.OFFER]
    
    for idx, stage_type in enumerate(stage_types):
        # Map CandidateStatus to StageType
        status_map = {
            CandidateStatus.NEW: StageType.NEW,
            CandidateStatus.SELECTED: StageType.SELECTED,
            CandidateStatus.SCREENING: StageType.SCREENING,
            CandidateStatus.INTERVIEW: StageType.INTERVIEW,
            CandidateStatus.OFFER: StageType.OFFER,
        }
        
        # Find candidates in this stage
        stage_candidates = [c for c in candidates if status_map.get(c.status) == stage_type]
        
        # Create stage entries for each candidate
        for candidate in stage_candidates:
            stage = PipelineStage(
                vacancy_id=vacancy_id,
                candidate_id=candidate.id,
                stage_type=stage_type,
                position=idx,
            )
            stages.append(stage)
    
    return stages


@router.post("/move", response_model=PipelineStageRead)
async def move_candidate(
    move_data: PipelineMoveRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Move candidate to a different stage in pipeline."""
    candidate = db.get(Candidate, move_data.candidate_id)
    if not candidate:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Candidate not found",
        )
    
    # Map StageType to CandidateStatus
    status_map = {
        StageType.NEW: CandidateStatus.NEW,
        StageType.SELECTED: CandidateStatus.SELECTED,
        StageType.SCREENING: CandidateStatus.SCREENING,
        StageType.INTERVIEW: CandidateStatus.INTERVIEW,
        StageType.OFFER: CandidateStatus.OFFER,
    }
    
    candidate.status = status_map[move_data.to_stage]
    db.add(candidate)
    db.commit()
    db.refresh(candidate)
    
    # Create or update pipeline stage
    statement = select(PipelineStage).where(
        PipelineStage.vacancy_id == candidate.vacancy_id,
        PipelineStage.candidate_id == candidate.id,
    )
    stage = db.exec(statement).first()
    
    if stage:
        stage.stage_type = move_data.to_stage
    else:
        stage = PipelineStage(
            vacancy_id=candidate.vacancy_id,
            candidate_id=candidate.id,
            stage_type=move_data.to_stage,
            position=0,
        )
        db.add(stage)
    
    db.commit()
    db.refresh(stage)
    
    return stage

