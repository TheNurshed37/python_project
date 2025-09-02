from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Annotated
from . import models
from .database import engine, SessionLocal

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

class StudentBase(BaseModel):
    s_name: str
    no_course: int
    s_marks: int

class StudentResponse(StudentBase):
    s_id: int
    class Config:
        orm_mode = True

class StudentNameMarksResponse(BaseModel):
    s_name: str
    s_marks: int
    class Config:
        orm_mode = True

# For POST request input
class StudentLookup(BaseModel):
    s_id: int
    s_name: str

# Dependency for DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]

# Get student by ID
@app.get("/students/id/{s_id}", response_model=StudentResponse)
async def get_student_by_id(s_id: int, db: db_dependency):
    student = db.query(models.Student).filter(models.Student.s_id == s_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


@app.get("/students/summary/{s_id}", response_model=StudentNameMarksResponse)
async def get_student_name_marks(s_id: int, db: db_dependency):
    student = db.query(models.Student).filter(models.Student.s_id == s_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


@app.get("/students/marks/{s_id}/{s_name}")
async def get_marks_by_id_and_name(s_id: int, s_name: str, db: db_dependency):
    student = db.query(models.Student).filter(models.Student.s_id == s_id, models.Student.s_name.ilike(s_name)).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    
    return {"s_marks": student.s_marks}


# find marks by s_id and s_name
@app.post("/students/marks")
async def get_marks_by_id_and_name(data: StudentLookup, db: db_dependency):
    student = db.query(models.Student).filter(models.Student.s_id == data.s_id,models.Student.s_name.ilike(data.s_name)).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    
    return {"s_marks": student.s_marks}

