"""Matching endpoints."""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from typing import List

from app.core.dependencies import get_db, get_current_active_user
from app.models.user import User
from app.models.vacancy import Vacancy
from app.models.candidate import MatchScore, MatchScoreRead

router = APIRouter()


@router.get("/vacancies/{vacancy_id}/matches", response_model=List[MatchScoreRead])
async def get_vacancy_matches(
    vacancy_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Get match scores for all candidates in a vacancy."""
    vacancy = db.get(Vacancy, vacancy_id)
    if not vacancy:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vacancy not found",
        )
    
    statement = select(MatchScore).where(MatchScore.vacancy_id == vacancy_id)
    match_scores = db.exec(statement).all()
    
    return match_scores

