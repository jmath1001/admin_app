from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from uuid import UUID
from datetime import datetime
from typing import List

# Import your local stuff
from database import get_db, seed_data, User, Session as SessionModel, Note as NoteModel
import schemas 

# 1. Initialize App ONCE
app = FastAPI(title="Tutoring Agency MVP")

# 2. Add Middleware ONCE
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Optional: Run this once to setup your 3 test users, then comment it out
# seed_data()

# --- USER ROUTES ---
@app.get("/users")
def list_users(db: Session = Depends(get_db)):
    return db.query(User).all()

@app.post("/users")
def create_user(name: str, email: str, role: str, db: Session = Depends(get_db)):
    new_user = User(name=name, email=email, role=role)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

# --- SESSION ROUTES ---
@app.get("/sessions/")
def list_sessions(tutor_id: str = None, db: Session = Depends(get_db)):
    query = db.query(SessionModel)
    if tutor_id:
        query = query.filter(SessionModel.tutor_id == tutor_id)
    return query.all()

@app.post("/sessions/")
def add_session(session: schemas.SessionCreate, db: Session = Depends(get_db)):
    db_session = SessionModel(**session.model_dump())
    db.add(db_session)
    db.commit()
    db.refresh(db_session)
    return db_session

@app.patch("/sessions/{session_id}")
def update_session_time(session_id: UUID, start_time: datetime, db: Session = Depends(get_db)):
    db_session = db.query(SessionModel).filter(SessionModel.id == session_id).first()
    if not db_session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    db_session.start_time = start_time
    db.commit()
    db.refresh(db_session)
    return db_session

# --- NOTE ROUTES ---
@app.get("/students/{student_id}/notes")
def get_notes(student_id: UUID, db: Session = Depends(get_db)):
    return db.query(NoteModel).join(SessionModel).filter(SessionModel.student_id == student_id).all()

@app.post("/notes/")
def add_note(note: schemas.NoteCreate, db: Session = Depends(get_db)):
    db_note = NoteModel(**note.model_dump())
    db.add(db_note)
    db.commit()
    db.refresh(db_note)
    return db_note