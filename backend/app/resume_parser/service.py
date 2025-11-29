"""Resume parsing service."""
import json
from typing import Dict, Any, Optional
from io import BytesIO
import pdfminer.high_level
from docx import Document

from app.storage.service import StorageService


class ResumeParserService:
    """Service for parsing resume files."""
    
    def __init__(self):
        """Initialize parser service."""
        self.storage_service = StorageService()
    
    async def parse_resume(self, file_path: str, file_type: str) -> Dict[str, Any]:
        """Parse a resume file and extract text."""
        # Download file from storage
        file_content = self.storage_service.download_file(file_path)
        
        # Extract text based on file type
        if file_type.lower() == "pdf":
            text = self._parse_pdf(file_content)
        elif file_type.lower() in ["docx", "doc"]:
            text = self._parse_docx(file_content)
        else:
            raise ValueError(f"Unsupported file type: {file_type}")
        
        return {
            "raw_text": text,
            "file_path": file_path,
            "file_type": file_type,
        }
    
    def _parse_pdf(self, file_content: bytes) -> str:
        """Extract text from PDF file."""
        try:
            pdf_file = BytesIO(file_content)
            text = pdfminer.high_level.extract_text(pdf_file)
            return text
        except Exception as e:
            raise Exception(f"Failed to parse PDF: {e}")
    
    def _parse_docx(self, file_content: bytes) -> str:
        """Extract text from DOCX file."""
        try:
            docx_file = BytesIO(file_content)
            doc = Document(docx_file)
            text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
            return text
        except Exception as e:
            raise Exception(f"Failed to parse DOCX: {e}")
    
    def structure_resume_data(self, raw_text: str) -> Dict[str, Any]:
        """Structure resume data (basic implementation)."""
        # This is a basic implementation
        # In production, this would use AI/ML to extract structured data
        lines = raw_text.split("\n")
        
        structured = {
            "name": "",
            "email": "",
            "phone": "",
            "skills": [],
            "experience": [],
            "education": [],
            "summary": "",
        }
        
        # Basic extraction (can be enhanced with regex/AI)
        for line in lines:
            line_lower = line.lower()
            if "@" in line and "." in line:
                structured["email"] = line.strip()
            elif any(char.isdigit() for char in line) and ("+" in line or "-" in line or "(" in line):
                structured["phone"] = line.strip()
        
        return structured

