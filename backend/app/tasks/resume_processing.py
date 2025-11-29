"""Background tasks for resume processing."""
from rq import get_current_job
from sqlmodel import Session, create_engine, select
import json

from app.core.config import settings
from app.core.database import engine
from app.models.candidate import Candidate, Resume, MatchScore
from app.models.vacancy import Vacancy
from app.resume_parser.service import ResumeParserService
from app.ai_screening.service import AIScreeningService


def process_resume_task(candidate_id: int, resume_id: int):
    """Background task to process a resume."""
    job = get_current_job()
    
    # Create database session
    with Session(engine) as db:
        try:
            # Get resume and candidate
            resume = db.get(Resume, resume_id)
            candidate = db.get(Candidate, candidate_id)
            vacancy = db.get(Vacancy, candidate.vacancy_id)
            
            if not resume or not candidate or not vacancy:
                raise ValueError("Resume, candidate, or vacancy not found")
            
            # Update status
            resume.processing_status = "processing"
            db.add(resume)
            db.commit()
            
            # Step 1: Parse resume
            parser_service = ResumeParserService()
            parsed_data = parser_service.parse_resume(resume.file_path, resume.file_type)
            resume.raw_text = parsed_data["raw_text"]
            
            # Step 2: Extract structured data using AI
            ai_service = AIScreeningService()
            structured_data = ai_service.extract_resume_data(resume.raw_text)
            
            resume.structured_data = json.dumps(structured_data)
            resume.skills = json.dumps(structured_data.get("skills", []))
            resume.experience = json.dumps(structured_data.get("experience", []))
            resume.education = json.dumps(structured_data.get("education", []))
            resume.summary = structured_data.get("summary", "")
            
            # Step 3: Generate AI summary
            ai_summary = ai_service.generate_ai_summary(resume.raw_text)
            resume.ai_summary = ai_summary
            
            # Step 4: Generate embedding
            embedding = ai_service.generate_embedding(resume.raw_text)
            # Store embedding as JSON string (will be converted to vector in DB)
            resume.embedding = json.dumps(embedding)
            
            # Step 5: Calculate match score
            match_result = ai_service.calculate_match_score(
                resume.raw_text,
                vacancy.description or "",
                vacancy.requirements,
            )
            
            # Create or update match score
            statement = select(MatchScore).where(
                MatchScore.candidate_id == candidate_id,
                MatchScore.vacancy_id == vacancy.id,
            )
            match_score = db.exec(statement).first()
            
            if match_score:
                match_score.score = match_result["score"]
                match_score.strengths = json.dumps(match_result.get("strengths", []))
                match_score.weaknesses = json.dumps(match_result.get("weaknesses", []))
                match_score.analysis = match_result.get("analysis", "")
            else:
                match_score = MatchScore(
                    candidate_id=candidate_id,
                    vacancy_id=vacancy.id,
                    score=match_result["score"],
                    strengths=json.dumps(match_result.get("strengths", [])),
                    weaknesses=json.dumps(match_result.get("weaknesses", [])),
                    analysis=match_result.get("analysis", ""),
                )
                db.add(match_score)
            
            # Update candidate with extracted data
            if structured_data.get("name"):
                candidate.full_name = structured_data["name"]
            if structured_data.get("email"):
                candidate.email = structured_data["email"]
            if structured_data.get("phone"):
                candidate.phone = structured_data["phone"]
            
            # Mark as completed
            resume.processing_status = "completed"
            
            db.add(resume)
            db.add(candidate)
            db.commit()
            
        except Exception as e:
            # Mark as failed
            resume = db.get(Resume, resume_id)
            if resume:
                resume.processing_status = "failed"
                db.add(resume)
                db.commit()
            raise e

