"""User model."""
from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from datetime import datetime
from enum import Enum


class UserRole(str, Enum):
    """User roles."""
    RECRUITER = "recruiter"
    HR_MANAGER = "hr_manager"
    HR_DIRECTOR = "hr_director"
    ADMIN = "admin"


class UserBase(SQLModel):
    """Base user model."""
    email: str = Field(unique=True, index=True)
    full_name: str
    role: UserRole = UserRole.RECRUITER
    is_active: bool = True


class User(UserBase, table=True):
    """User database model."""
    __tablename__ = "users"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    hashed_password: str
    
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow, sa_column_kwargs={"onupdate": datetime.utcnow})
    
    # Relationships
    vacancies: List["Vacancy"] = Relationship(back_populates="created_by_user")


class UserCreate(SQLModel):
    """User creation schema."""
    email: str
    password: str
    full_name: str
    role: UserRole = UserRole.RECRUITER


class UserRead(UserBase):
    """User read schema."""
    id: int
    created_at: datetime
    updated_at: datetime


class UserUpdate(SQLModel):
    """User update schema."""
    email: Optional[str] = None
    full_name: Optional[str] = None
    role: Optional[UserRole] = None
    is_active: Optional[bool] = None

