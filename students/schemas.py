from pydantic import BaseModel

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