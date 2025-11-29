"""Vacancy endpoints."""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from typing import List

from app.core.dependencies import get_db, get_current_active_user
from app.models.user import User
from app.models.vacancy import Vacancy, VacancyCreate, VacancyRead, VacancyUpdate, VacancyGenerateRequest
from app.ai_screening.service import AIScreeningService

router = APIRouter()


@router.get("/", response_model=List[VacancyRead])
async def list_vacancies(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
    skip: int = 0,
    limit: int = 100,
):
    """List all vacancies."""
    statement = select(Vacancy).offset(skip).limit(limit)
    vacancies = db.exec(statement).all()
    return vacancies


@router.post("/", response_model=VacancyRead, status_code=status.HTTP_201_CREATED)
async def create_vacancy(
    vacancy_data: VacancyCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Create a new vacancy."""
    vacancy = Vacancy(
        **vacancy_data.model_dump(),
        created_by=current_user.id,
    )
    
    db.add(vacancy)
    db.commit()
    db.refresh(vacancy)
    
    return vacancy


@router.get("/{vacancy_id}", response_model=VacancyRead)
async def get_vacancy(
    vacancy_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Get a specific vacancy."""
    vacancy = db.get(Vacancy, vacancy_id)
    if not vacancy:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vacancy not found",
        )
    return vacancy


@router.put("/{vacancy_id}", response_model=VacancyRead)
async def update_vacancy(
    vacancy_id: int,
    vacancy_data: VacancyUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Update a vacancy."""
    vacancy = db.get(Vacancy, vacancy_id)
    if not vacancy:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vacancy not found",
        )
    
    update_data = vacancy_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(vacancy, field, value)
    
    db.add(vacancy)
    db.commit()
    db.refresh(vacancy)
    
    return vacancy


@router.post("/{vacancy_id}/generate", response_model=VacancyRead)
async def generate_vacancy_description(
    vacancy_id: int,
    generate_data: VacancyGenerateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Generate vacancy description using AI."""
    vacancy = db.get(Vacancy, vacancy_id)
    if not vacancy:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vacancy not found",
        )
    
    # Use AI service to generate description
    ai_service = AIScreeningService()
    generated_description = await ai_service.generate_vacancy_description(
        title=generate_data.title,
        requirements=generate_data.requirements,
        skills=generate_data.skills,
    )
    
    vacancy.description = generated_description
    db.add(vacancy)
    db.commit()
    db.refresh(vacancy)
    
    return vacancy

