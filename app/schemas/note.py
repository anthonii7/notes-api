from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class NoteCreate(BaseModel):
    """what the client sends"""
    title: str = Field(min_length=1, max_length=200)
    content: str = Field(min_length=1)
    category: Optional[str] = Field(default=None, max_length=50)
    is_pinned: bool = False


class NoteResponse(BaseModel):
    """what the API sends back"""
    id: int
    title: str
    content: str
    category: Optional[str]
    is_pinned: bool
    created_at: datetime

    # lets Pydantic read from the SQLAlchemy Note object (note.title, not note["title"])
    model_config = ConfigDict(from_attributes=True)
