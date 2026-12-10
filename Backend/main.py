
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from database import engine, get_db, Base
from models import Courses, Students, Users

from schemas import (
    CourseCreate,
    CourseUpdate,
    CourseResponse,
    StudentCreate,
    StudentUpdate,
    StudentResponse,
    UserCreate,
    LoginRequest,
    TokenResponse
)

from auth import (
    hash_password,
    verify_password,
    create_access_token,
    get_current_user,
    get_current_admin_user,
    get_current_student_user
)


# Create database tables
Base.metadata.create_all(bind=engine)


# Initialize FastAPI
app = FastAPI(
    title="Student and Course Management System",
    description="API with Admin and Student Role-Based Authentication"
)


# CORS Configuration
# Allows HTML, CSS and JavaScript frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "http://127.0.0.1:5501",
        "http://localhost:5501"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# ---------------- HOME API ----------------

@app.get("/")
def home():
    return {
        "message": "Student and Course Management System API is running"
    }


# ---------------- AUTHENTICATION APIs ----------------


# Register Student Account
@app.post("/register/", status_code=status.HTTP_201_CREATED)
def register_user(user: UserCreate, db: Session = Depends(get_db)):

    try:
        existing_username = db.query(Users).filter(
            Users.username == user.username
        ).first()

        if existing_username:
            raise HTTPException(
                status_code=409,
                detail="Username already exists"
            )

        existing_email = db.query(Users).filter(
            Users.email == user.email
        ).first()

        if existing_email:
            raise HTTPException(
                status_code=409,
                detail="Email already registered"
            )

        student = db.query(Students).filter(
            Students.student_id == user.student_id
        ).first()

        if not student:
            raise HTTPException(
                status_code=404,
                detail="Student record not found"
            )

        if student.email != user.email:
            raise HTTPException(
                status_code=403,
                detail="Email does not match the student record"
            )

        existing_account = db.query(Users).filter(
            Users.student_id == user.student_id
        ).first()

        if existing_account:
            raise HTTPException(
                status_code=409,
                detail="This student already has an account"
            )

        hashed_password = hash_password(user.password)

        new_user = Users(
            username=user.username,
            email=user.email,
            hashed_password=hashed_password,
            role="student",
            student_id=user.student_id
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return {
            "message": "Student registered successfully",
            "user_id": new_user.user_id,
            "username": new_user.username,
            "role": new_user.role
        }

    except HTTPException:
        raise

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Registration conflicts with existing data"
        )

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Database error during registration"
        )


# Login User
@app.post("/login/", response_model=TokenResponse)
def login_user(user: LoginRequest, db: Session = Depends(get_db)):

    try:
        existing_user = db.query(Users).filter(
            Users.email == user.email
        ).first()

        if not existing_user or not verify_password(
            user.password,
            existing_user.hashed_password
        ):
            raise HTTPException(
                status_code=401,
                detail="Invalid email or password"
            )

        access_token = create_access_token(
            data={
                "sub": str(existing_user.user_id),
                "role": existing_user.role
            }
        )

        return {
            "access_token": access_token,
            "token_type": "bearer"
        }

    except HTTPException:
        raise

    except SQLAlchemyError:
        raise HTTPException(
            status_code=500,
            detail="Database error during login"
        )


# ---------------- COURSE APIs ----------------


# Add Course - Admin Only
@app.post(
    "/courses/",
    response_model=CourseResponse,
    status_code=status.HTTP_201_CREATED
)
def create_course(
    course: CourseCreate,
    db: Session = Depends(get_db),
    current_user: Users = Depends(get_current_admin_user)
):

    try:
        existing_course = db.query(Courses).filter(
            Courses.course_code == course.course_code.strip()
        ).first()

        if existing_course:
            raise HTTPException(
                status_code=409,
                detail="Course code already exists"
            )

        if course.course_duration <= 0:
            raise HTTPException(
                status_code=422,
                detail="Course duration must be greater than zero"
            )

        if not course.course_name.strip() or not course.course_code.strip():
            raise HTTPException(
                status_code=422,
                detail="Course name and code cannot be empty"
            )

        new_course = Courses(
            course_name=course.course_name.strip(),
            course_code=course.course_code.strip(),
            course_duration=course.course_duration
        )

        db.add(new_course)
        db.commit()
        db.refresh(new_course)

        return new_course

    except HTTPException:
        raise

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Course could not be created due to duplicate data"
        )

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Database error while creating course"
        )


# Get All Courses - Authenticated Users
@app.get("/courses/", response_model=list[CourseResponse])
def get_courses(
    db: Session = Depends(get_db),
    current_user: Users = Depends(get_current_user)
):

    try:
        courses = db.query(Courses).all()
        return courses

    except SQLAlchemyError:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve courses"
        )


# Get Course by ID - Authenticated Users
@app.get("/courses/{course_id}", response_model=CourseResponse)
def get_course(
    course_id: int,
    db: Session = Depends(get_db),
    current_user: Users = Depends(get_current_user)
):

    try:
        course = db.query(Courses).filter(
            Courses.course_id == course_id
        ).first()

        if not course:
            raise HTTPException(
                status_code=404,
                detail="Course not found"
            )

        return course

    except HTTPException:
        raise

    except SQLAlchemyError:
        raise HTTPException(
            status_code=500,
            detail="Database error while retrieving course"
        )


# Update Course - Admin Only
@app.put("/courses/{course_id}", response_model=CourseResponse)
def update_course(
    course_id: int,
    course: CourseUpdate,
    db: Session = Depends(get_db),
    current_user: Users = Depends(get_current_admin_user)
):

    try:
        existing_course = db.query(Courses).filter(
            Courses.course_id == course_id
        ).first()

        if not existing_course:
            raise HTTPException(
                status_code=404,
                detail="Course not found"
            )

        update_data = course.model_dump(exclude_unset=True)

        if not update_data:
            raise HTTPException(
                status_code=400,
                detail="No fields provided for update"
            )

        for field, value in update_data.items():

            if value is None:
                raise HTTPException(
                    status_code=422,
                    detail=f"{field} cannot be null"
                )

            if isinstance(value, str) and not value.strip():
                raise HTTPException(
                    status_code=422,
                    detail=f"{field} cannot be empty"
                )

        if "course_duration" in update_data:
            if update_data["course_duration"] <= 0:
                raise HTTPException(
                    status_code=422,
                    detail="Course duration must be greater than zero"
                )

        if "course_code" in update_data:

            update_data["course_code"] = update_data["course_code"].strip()

            duplicate_course = db.query(Courses).filter(
                Courses.course_code == update_data["course_code"],
                Courses.course_id != course_id
            ).first()

            if duplicate_course:
                raise HTTPException(
                    status_code=409,
                    detail="Course code already exists"
                )

        if "course_name" in update_data:
            update_data["course_name"] = update_data["course_name"].strip()

        for key, value in update_data.items():
            setattr(existing_course, key, value)

        db.commit()
        db.refresh(existing_course)

        return existing_course

    except HTTPException:
        raise

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Course update conflicts with existing data"
        )

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Database error while updating course"
        )


# Delete Course - Admin Only
@app.delete("/courses/{course_id}")
def delete_course(
    course_id: int,
    db: Session = Depends(get_db),
    current_user: Users = Depends(get_current_admin_user)
):

    try:
        course = db.query(Courses).filter(
            Courses.course_id == course_id
        ).first()

        if not course:
            raise HTTPException(
                status_code=404,
                detail="Course not found"
            )

        enrolled_students = db.query(Students).filter(
            Students.course_id == course_id
        ).first()

        if enrolled_students:
            raise HTTPException(
                status_code=409,
                detail="Cannot delete course because students are enrolled in it"
            )

        db.delete(course)
        db.commit()

        return {
            "message": "Course deleted successfully",
            "course_id": course_id
        }

    except HTTPException:
        raise

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Cannot delete course because related records exist"
        )

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Database error while deleting course"
        )


# ---------------- STUDENT APIs ----------------


# Add Student - Admin Only
@app.post(
    "/students/",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED
)
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db),
    current_user: Users = Depends(get_current_admin_user)
):

    try:
        existing_student = db.query(Students).filter(
            Students.email == student.email
        ).first()

        if existing_student:
            raise HTTPException(
                status_code=409,
                detail="Student with this email already exists"
            )

        existing_course = db.query(Courses).filter(
            Courses.course_id == student.course_id
        ).first()

        if not existing_course:
            raise HTTPException(
                status_code=404,
                detail="Selected course does not exist"
            )

        new_student = Students(
            name=student.name.strip(),
            email=student.email,
            course_id=student.course_id
        )

        if not new_student.name:
            raise HTTPException(
                status_code=422,
                detail="Student name cannot be empty"
            )

        db.add(new_student)
        db.commit()
        db.refresh(new_student)

        return new_student

    except HTTPException:
        raise

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Student could not be created due to duplicate data"
        )

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Database error while registering student"
        )


# Get All Students - Admin Only
@app.get("/students/", response_model=list[StudentResponse])
def get_students(
    db: Session = Depends(get_db),
    current_user: Users = Depends(get_current_admin_user)
):

    try:
        students = db.query(Students).all()
        return students

    except SQLAlchemyError:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve students"
        )


# Get Student by ID - Admin or That Student
@app.get("/students/{student_id}", response_model=StudentResponse)
def get_student(
    student_id: int,
    db: Session = Depends(get_db),
    current_user: Users = Depends(get_current_user)
):

    try:
        student = db.query(Students).filter(
            Students.student_id == student_id
        ).first()

        if not student:
            raise HTTPException(
                status_code=404,
                detail="Student not found"
            )

        # Student can only view their own record
        if current_user.role == "student":
            if current_user.student_id != student_id:
                raise HTTPException(
                    status_code=403,
                    detail="You can only view your own student details"
                )

        elif current_user.role != "admin":
            raise HTTPException(
                status_code=403,
                detail="Access denied"
            )

        return student

    except HTTPException:
        raise

    except SQLAlchemyError:
        raise HTTPException(
            status_code=500,
            detail="Database error while retrieving student"
        )


# Get Students in a Course - Admin Only
@app.get(
    "/courses/{course_id}/students",
    response_model=list[StudentResponse]
)
def get_students_by_course(
    course_id: int,
    db: Session = Depends(get_db),
    current_user: Users = Depends(get_current_admin_user)
):

    try:
        course = db.query(Courses).filter(
            Courses.course_id == course_id
        ).first()

        if not course:
            raise HTTPException(
                status_code=404,
                detail="Course not found"
            )

        students = db.query(Students).filter(
            Students.course_id == course_id
        ).all()

        return students

    except HTTPException:
        raise

    except SQLAlchemyError:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve students for this course"
        )


# Update Student - Admin Only
@app.put("/students/{student_id}", response_model=StudentResponse)
def update_student(
    student_id: int,
    student: StudentUpdate,
    db: Session = Depends(get_db),
    current_user: Users = Depends(get_current_admin_user)
):

    try:
        existing_student = db.query(Students).filter(
            Students.student_id == student_id
        ).first()

        if not existing_student:
            raise HTTPException(
                status_code=404,
                detail="Student not found"
            )

        update_data = student.model_dump(exclude_unset=True)

        if not update_data:
            raise HTTPException(
                status_code=400,
                detail="No fields provided for update"
            )

        for field, value in update_data.items():

            if value is None or (
                isinstance(value, str) and not value.strip()
            ):
                raise HTTPException(
                    status_code=422,
                    detail=f"{field} cannot be empty or null"
                )

        if "course_id" in update_data:

            course = db.query(Courses).filter(
                Courses.course_id == update_data["course_id"]
            ).first()

            if not course:
                raise HTTPException(
                    status_code=404,
                    detail="Selected course does not exist"
                )

        if "email" in update_data:

            duplicate_email = db.query(Students).filter(
                Students.email == update_data["email"],
                Students.student_id != student_id
            ).first()

            if duplicate_email:
                raise HTTPException(
                    status_code=409,
                    detail="Email already belongs to another student"
                )

        for key, value in update_data.items():
            setattr(existing_student, key, value)

        db.commit()
        db.refresh(existing_student)

        return existing_student

    except HTTPException:
        raise

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Student update conflicts with existing data"
        )

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Database error while updating student"
        )


# Delete Student - Admin Only
@app.delete("/students/{student_id}")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db),
    current_user: Users = Depends(get_current_admin_user)
):

    try:
        student = db.query(Students).filter(
            Students.student_id == student_id
        ).first()

        if not student:
            raise HTTPException(
                status_code=404,
                detail="Student not found"
            )

        db.delete(student)
        db.commit()

        return {
            "message": "Student deleted successfully",
            "student_id": student_id
        }

    except HTTPException:
        raise

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Cannot delete student because related records exist"
        )

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Database error while deleting student"
        )


# ---------------- STUDENT PROFILE API ----------------


# Student can view only their own profile
@app.get("/my-profile/", response_model=StudentResponse)
def get_my_profile(
    db: Session = Depends(get_db),
    current_user: Users = Depends(get_current_student_user)
):

    try:
        student = db.query(Students).filter(
            Students.student_id == current_user.student_id
        ).first()

        if not student:
            raise HTTPException(
                status_code=404,
                detail="Student profile not found"
            )

        return student

    except HTTPException:
        raise

    except SQLAlchemyError:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve student profile"
        )
