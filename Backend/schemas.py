
from pydantic import BaseModel, EmailStr, ConfigDict
from typing import Optional


#Course Schemas

class CourseCreate(BaseModel):
    course_name: str
    course_code: str
    course_duration: int


class CourseUpdate(BaseModel):
    course_name: Optional[str] = None
    course_code: Optional[str] = None
    course_duration: Optional[int] = None


class CourseResponse(BaseModel):
    course_id: int
    course_name: str
    course_code: str
    course_duration: int

    model_config = ConfigDict(from_attributes=True)


#Student Schemas

class StudentCreate(BaseModel):
    name: str
    email: EmailStr
    course_id: int


class StudentUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    course_id: Optional[int] = None


class StudentResponse(BaseModel):
    student_id: int
    name: str
    email: EmailStr
    course: CourseResponse

    model_config = ConfigDict(from_attributes=True)


#user Schemas


class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    student_id: int



class UserResponse(BaseModel):
    user_id: int
    username: str
    email: EmailStr
    role: str
    student_id: Optional[int] = None

    model_config = ConfigDict(from_attributes=True)


#Authentication Schemas

class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str
