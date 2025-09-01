from sqlalchemy import Column, Integer, String
from .database import Base

class Student(Base):
    __tablename__ = "students"

    s_id = Column(Integer, primary_key=True, index=True)
    s_name = Column(String)
    no_course = Column(Integer)
    s_marks = Column(Integer)



