from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

# NEW (Assumes these files are in the same directory)
import models
import database
import quiz_data

app = FastAPI()

models.Base.metadata.create_all(bind=database.engine)

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/student/register")
def register_student(name: str, email: str, password: str, db: Session = Depends(get_db)):
    student = models.Student(name=name, email=email, password=password)
    db.add(student)
    db.commit()
    db.refresh(student)
    return {"message": "Registered successfully", "student_id": student.id}

@app.post("/student/login")
def login_student(email: str, password: str, db: Session = Depends(get_db)):
    student = db.query(models.Student).filter(models.Student.email == email, models.Student.password == password).first()
    if not student:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"message": "Login successful", "student_id": student.id}

@app.get("/quiz/questions/{topic}")
def get_questions(topic: str):
    if topic not in quiz_data.QUIZ:
        raise HTTPException(status_code=404, detail="Topic not found")
    return quiz_data.QUIZ[topic]
