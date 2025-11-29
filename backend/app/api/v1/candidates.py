"""Candidate endpoints."""
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Query
from sqlmodel import Session, select
from typing import List, Optional

from app.core.dependencies import get_db, get_current_active_user
from app.models.user import User
from app.models.candidate import Candidate, CandidateCreate, CandidateRead, CandidateUpdate, CandidateStatus
from app.models.vacancy import Vacancy
from app.storage.service import StorageService
from app.core.redis_client import task_queue

router = APIRouter()


@router.get("/", response_model=List[CandidateRead])
async def list_candidates(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
    vacancy_id: Optional[int] = None,
    status: Optional[CandidateStatus] = None,
    skip: int = 0,
    limit: int = 100,
):
    """List candidates with optional filters."""
    statement = select(Candidate)
    
    if vacancy_id:
        statement = statement.where(Candidate.vacancy_id == vacancy_id)
    if status:
        statement = statement.where(Candidate.status == status)
    
    statement = statement.offset(skip).limit(limit)
    candidates = db.exec(statement).all()
    return candidates


@router.post("/upload", response_model=CandidateRead, status_code=status.HTTP_201_CREATED)
async def upload_resume(
    vacancy_id: int,
    file: UploadFile = File(...),
    full_name: Optional[str] = None,
    email: Optional[str] = None,
    phone: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Upload a resume and create a candidate."""
    # Check if vacancy exists
    vacancy = db.get(Vacancy, vacancy_id)
    if not vacancy:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vacancy not found",
        )
    
    # Validate file type
    if not file.filename:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="File name is required",
        )
    
    file_ext = file.filename.split(".")[-1].lower()
    if file_ext not in ["pdf", "docx", "doc"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only PDF and DOCX files are supported",
        )
    
    # Upload file to storage
    storage_service = StorageService()
    file_path = await storage_service.upload_file(file, file.filename)
    
    # Create candidate
    candidate = Candidate(
        full_name=full_name or file.filename,
        email=email,
        phone=phone,
        vacancy_id=vacancy_id,
        status=CandidateStatus.NEW,
    )
    
    db.add(candidate)
    db.commit()
    db.refresh(candidate)
    
    # Create resume record
    from app.models.candidate import Resume
    resume = Resume(
        candidate_id=candidate.id,
        file_path=file_path,
        file_name=file.filename,
        file_type=file_ext,
        processing_status="pending",
    )
    
    db.add(resume)
    db.commit()
    db.refresh(resume)
    
    # Queue background task for processing
    from app.tasks.resume_processing import process_resume_task
    task_queue.enqueue(process_resume_task, candidate.id, resume.id)
    
    return candidate


@router.get("/{candidate_id}", response_model=CandidateRead)
async def get_candidate(
    candidate_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Get a specific candidate."""
    candidate = db.get(Candidate, candidate_id)
    if not candidate:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Candidate not found",
        )
    return candidate


@router.put("/{candidate_id}", response_model=CandidateRead)
async def update_candidate(
    candidate_id: int,
    candidate_data: CandidateUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Update a candidate."""
    candidate = db.get(Candidate, candidate_id)
    if not candidate:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Candidate not found",
        )
    
    update_data = candidate_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(candidate, field, value)
    
    db.add(candidate)
    db.commit()
    db.refresh(candidate)
    
    return candidate


@router.post("/{candidate_id}/move-stage", response_model=CandidateRead)
async def move_candidate_stage(
    candidate_id: int,
    new_status: CandidateStatus,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Move candidate to a new stage."""
    candidate = db.get(Candidate, candidate_id)
    if not candidate:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Candidate not found",
        )
    
    candidate.status = new_status
    db.add(candidate)
    db.commit()
    db.refresh(candidate)
    
    return candidate

