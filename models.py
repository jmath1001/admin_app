import uuid
from sqlalchemy import Column, String, Float, ForeignKey, Text, TIMESTAMP, DateTime
from sqlalchemy.types import UUID # Built-in SQLAlchemy UUID
from sqlalchemy.sql import func
from database import Base

class User(Base):
    __tablename__ = "users"
    # Using default=uuid.uuid4 ensures a new ID is generated automatically
    id = Column(UUID, primary_key=True, default=uuid.uuid4)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True)
    role = Column(String, nullable=False)
    created_at = Column(DateTime, server_default=func.now())

class Session(Base):
    __tablename__ = "sessions"
    id = Column(UUID, primary_key=True, default=uuid.uuid4)
    tutor_id = Column(UUID, ForeignKey("users.id"))
    student_id = Column(UUID, ForeignKey("users.id"))
    subject = Column(String, nullable=False)
    start_time = Column(DateTime, nullable=False)
    duration_hours = Column(Float, default=1)
    status = Column(String, default="scheduled")
    created_at = Column(DateTime, server_default=func.now())

class StudentHours(Base):
    __tablename__ = "student_hours"
    student_id = Column(UUID, ForeignKey("users.id"), primary_key=True)
    total_hours = Column(Float, default=0)
    hours_used = Column(Float, default=0)

class Note(Base):
    __tablename__ = "notes"
    id = Column(UUID, primary_key=True, default=uuid.uuid4)
    session_id = Column(UUID, ForeignKey("sessions.id"))
    tutor_id = Column(UUID, ForeignKey("users.id"))
    content = Column(Text, nullable=False)
    created_at = Column(DateTime, server_default=func.now())