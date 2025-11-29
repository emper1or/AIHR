"""Task status endpoints."""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select

from app.core.dependencies import get_db, get_current_active_user
from app.models.user import User
from app.models.candidate import Resume

router = APIRouter()


@router.get("/tasks/{task_id}/status")
async def get_task_status(
    task_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Get status of a background task."""
    # For now, we'll check resume processing status
    # In production, you'd query RQ for task status
    try:
        resume_id = int(task_id)
        resume = db.get(Resume, resume_id)
        if not resume:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found",
            )
        
        return {
            "task_id": task_id,
            "status": resume.processing_status,
            "completed": resume.processing_status == "completed",
            "failed": resume.processing_status == "failed",
        }
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid task ID",
        )

