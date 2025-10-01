from sqlalchemy import Column, Integer, String
# NEW (Uses an absolute import)
from database import Base

from sqlalchemy import Column, Integer, String


class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, index=True)
    name = Column
    email = Column(String, unique=True, index=True)
    password = Column(String)
