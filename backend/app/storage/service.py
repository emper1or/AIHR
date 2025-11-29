"""Storage service for file management."""
import uuid
from datetime import timedelta
from fastapi import UploadFile
from minio import Minio
from minio.error import S3Error
import io

from app.core.config import settings


class StorageService:
    """Service for managing file storage with MinIO."""
    
    def __init__(self):
        """Initialize MinIO client."""
        self.client = Minio(
            settings.MINIO_ENDPOINT,
            access_key=settings.MINIO_ACCESS_KEY,
            secret_key=settings.MINIO_SECRET_KEY,
            secure=settings.MINIO_SECURE,
        )
        self.bucket_name = settings.MINIO_BUCKET_NAME
        self._ensure_bucket_exists()
    
    def _ensure_bucket_exists(self):
        """Ensure the bucket exists, create if not."""
        try:
            if not self.client.bucket_exists(self.bucket_name):
                self.client.make_bucket(self.bucket_name)
        except S3Error as e:
            print(f"Error ensuring bucket exists: {e}")
    
    async def upload_file(self, file: UploadFile, original_filename: str) -> str:
        """Upload a file to storage and return the file path."""
        # Generate unique filename
        file_ext = original_filename.split(".")[-1] if "." in original_filename else ""
        unique_filename = f"{uuid.uuid4()}.{file_ext}" if file_ext else str(uuid.uuid4())
        file_path = f"resumes/{unique_filename}"
        
        # Read file content
        file_content = await file.read()
        file_size = len(file_content)
        
        # Upload to MinIO
        try:
            self.client.put_object(
                self.bucket_name,
                file_path,
                io.BytesIO(file_content),
                file_size,
                content_type=file.content_type or "application/octet-stream",
            )
        except S3Error as e:
            raise Exception(f"Failed to upload file: {e}")
        
        return file_path
    
    def get_file_url(self, file_path: str, expires: timedelta = timedelta(hours=1)) -> str:
        """Get a presigned URL for a file."""
        try:
            url = self.client.presigned_get_object(
                self.bucket_name,
                file_path,
                expires=expires,
            )
            return url
        except S3Error as e:
            raise Exception(f"Failed to generate file URL: {e}")
    
    def download_file(self, file_path: str) -> bytes:
        """Download a file from storage."""
        try:
            response = self.client.get_object(self.bucket_name, file_path)
            data = response.read()
            response.close()
            response.release_conn()
            return data
        except S3Error as e:
            raise Exception(f"Failed to download file: {e}")

