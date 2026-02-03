from sqlalchemy.orm import Session
from models import Session as SessionModel, Note as NoteModel

# Sessions
def get_sessions_by_tutor(db: Session, tutor_id: str):
    return db.query(SessionModel).filter(SessionModel.tutor_id == tutor_id).all()

def create_session(db: Session, session: SessionModel):
    db.add(session)
    db.commit()
    db.refresh(session)
    return session

# Notes
def get_notes_by_student(db: Session, student_id: str):
    return db.query(NoteModel).join(SessionModel, NoteModel.session_id==SessionModel.id)\
             .filter(SessionModel.student_id == student_id).all()

def create_note(db: Session, note: NoteModel):
    db.add(note)
    db.commit()
    db.refresh(note)
    return note
