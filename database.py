import os, uuid
from sqlalchemy import create_engine, Column, String, Float, ForeignKey, Text, DateTime, Index
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.pool import StaticPool
from sqlalchemy.sql import func
from sqlalchemy.types import UUID

# 1. SETUP
DATABASE_URL = "sqlite:///./tutoring.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False}, poolclass=StaticPool)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# 2. MODELS (Exactly what you asked for)
class User(Base):
    __tablename__ = "users"
    id = Column(UUID, primary_key=True, default=uuid.uuid4)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    role = Column(String, server_default='student') # admin, tutor, student
    created_at = Column(DateTime, server_default=func.now())

class Session(Base):
    __tablename__ = "sessions"
    id = Column(UUID, primary_key=True, default=uuid.uuid4)
    tutor_id = Column(UUID, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    student_id = Column(UUID, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    subject = Column(String, nullable=False)
    start_time = Column(DateTime, nullable=False)
    duration_hours = Column(Float, default=1.0)
    status = Column(String, default='scheduled')
    created_at = Column(DateTime, server_default=func.now())

class StudentHours(Base):
    __tablename__ = "student_hours"
    student_id = Column(UUID, ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    total_hours = Column(Float, default=0.0)
    hours_used = Column(Float, default=0.0)

class Note(Base):
    __tablename__ = "notes"
    id = Column(UUID, primary_key=True, default=uuid.uuid4)
    session_id = Column(UUID, ForeignKey("sessions.id", ondelete="CASCADE"), nullable=False)
    tutor_id = Column(UUID, ForeignKey("users.id"), nullable=False)
    content = Column(Text, nullable=False)
    created_at = Column(DateTime, server_default=func.now())

# 3. DB UTILS
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 4. THE SEEDER (The "Rocket Science" shortcut)
def seed_data():
    Base.metadata.drop_all(bind=engine) # Wipes old data
    Base.metadata.create_all(bind=engine) # Creates new tables
    
    db = SessionLocal()
    # Create a Tutor
    tutor = User(name="Big Tutor", email="tutor@test.com", role="tutor")
    # Create a Student
    student = User(name="Small Student", email="student@test.com", role="student")
    
    db.add_all([tutor, student])
    db.commit()
    print(f"✅ DB Reset! Seeded Tutor: {tutor.id} and Student: {student.id}")
    db.close()