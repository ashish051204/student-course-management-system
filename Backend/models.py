
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from database import Base


# Course Table
class Courses(Base):
    __tablename__ = "courses"

    course_id = Column(Integer, primary_key=True, index=True)
    course_name = Column(String(255), nullable=False)
    course_code = Column(String(50), unique=True, nullable=False)
    course_duration = Column(Integer, nullable=False)

    students = relationship("Students", back_populates="course")


# Student Table
class Students(Base):
    __tablename__ = "students"

    student_id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, nullable=False)

    course_id = Column(Integer, ForeignKey("courses.course_id"), nullable=False)

    course = relationship("Courses", back_populates="students")


# User Table
class Users(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, index=True)
    username = Column(String(255), unique=True, nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    role = Column(String(50), nullable=False, default="student")

    student_id = Column(Integer, ForeignKey("students.student_id"), unique=True, nullable=True)

    student = relationship("Students")
