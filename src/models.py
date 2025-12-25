"""
Task model for the CLI Todo Application using Pydantic for validation
"""
from typing import Optional
from pydantic import BaseModel, Field, field_validator


class TaskBase(BaseModel):
    """Base schema for task data"""
    title: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field("", max_length=500)

    @field_validator('title')
    @classmethod
    def title_must_not_be_blank(cls, v: str) -> str:
        """Ensure title is not just whitespace"""
        if not v.strip():
            raise ValueError("Title cannot be empty or whitespace")
        return v.strip()


class TaskCreate(TaskBase):
    """Schema for creating a new task"""
    pass


class TaskUpdate(BaseModel):
    """Schema for updating an existing task"""
    title: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)

    @field_validator('title')
    @classmethod
    def title_must_not_be_blank(cls, v: Optional[str]) -> Optional[str]:
        """Ensure title is not just whitespace if provided"""
        if v is not None and not v.strip():
            raise ValueError("Title cannot be empty or whitespace")
        return v.strip() if v is not None else None


class Task(TaskBase):
    """Full task model including ID and hardware status"""
    id: int
    completed: bool = False