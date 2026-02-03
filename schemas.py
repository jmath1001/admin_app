from pydantic import BaseModel, ConfigDict
from datetime import datetime
from uuid import UUID

class SessionBase(BaseModel):
    tutor_id: UUID
    student_id: UUID
    subject: str
    start_time: datetime
    duration_hours: float = 1.0

class SessionCreate(SessionBase):
    pass

class NoteBase(BaseModel):
    session_id: UUID
    tutor_id: UUID
    content: str

class NoteCreate(NoteBase):
    pass

# This allows FastAPI to return SQLAlchemy objects as JSON
class BaseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)