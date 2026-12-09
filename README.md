
# Student and Course Management System

A backend application developed using **Python, FastAPI, SQLAlchemy, and SQLite** to manage students, courses, and user authentication with role-based access control.

## 1. Project Overview

The Student and Course Management System provides APIs to manage student records and their associated courses.

The application supports two user roles:

- **Admin:** Can create, view, update, and delete courses and student records.
- **Student:** Can view their own profile and associated course information.

JWT-based authentication is used to secure the API endpoints.

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| SQLite | Database |
| SQLAlchemy | ORM and database operations |
| Pydantic | Data validation |
| JWT | Authentication |
| pwdlib | Password hashing |
| Swagger UI | API testing |

## 3. Project Features

### Course Management
- Add new courses.
- Retrieve all courses.
- Retrieve a course by ID.
- Update course details.
- Delete courses.

### Student Management
- Add students with course assignment.
- Retrieve all students with course information.
- Retrieve students enrolled in a specific course.
- Retrieve student details by ID.
- Update student details and course assignment.
- Delete student records.

### Authentication and Authorization
- Admin and Student registration.
- Login using email and password.
- JWT access token generation.
- Password hashing.
- Role-based API access.
- Students can only view their own information.

## 4. Project Structure

```text
Student and Course Management System/
│
├── venv/
│
├── database.py
├── models.py
├── schemas.py
├── auth.py
├── main.py
├── create_admin.py
│
├── schema.sql
├── requirements.txt
└── README.md
```

## 5. Database Design

The application uses SQLite with three main tables.

### Courses Table

| Column | Data Type | Constraint |
| course_id | INTEGER | Primary Key |
| course_name | VARCHAR(255) | NOT NULL |
| course_code | VARCHAR(50) | UNIQUE, NOT NULL |
| course_duration | INTEGER | NOT NULL |

### Students Table

| Column | Data Type | Constraint |
| student_id | INTEGER | Primary Key |
| name | VARCHAR(255) | NOT NULL |
| email | VARCHAR(255) | UNIQUE, NOT NULL |
| course_id | INTEGER | Foreign Key |

### Users Table

| Column | Data Type | Constraint |
| user_id | INTEGER | Primary Key |
| username | VARCHAR(255) | UNIQUE, NOT NULL |
| email | VARCHAR(255) | UNIQUE, NOT NULL |
| hashed_password | VARCHAR(255) | NOT NULL |
| role | VARCHAR(50) | NOT NULL |
| student_id | INTEGER | Unique Foreign Key, Nullable |

## 6. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone <your-github-repository-url>
```

Navigate into the project directory:

```bash
cd Student-and-Course-Management-System
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment.

For Windows:

```bash
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Create the Admin Account

Run the following command:

```bash
python create_admin.py
```

Enter the admin username, email, and password when prompted.

### Step 5: Run the Application

```bash
python -m uvicorn main:app --reload
```

The application will start at:

```text
http://127.0.0.1:8000
```

## 7. API Documentation

FastAPI provides interactive Swagger documentation.

Open:

```text
http://127.0.0.1:8000/docs
```

### Authentication APIs

| Method | Endpoint | Description |
| POST | /register/ | Register a student |
| POST | /login/ | Login and generate JWT token |

### Course APIs

| Method | Endpoint | Description |
| POST | /courses/ | Create a course |
| GET | /courses/ | Get all courses |
| GET | /courses/{course_id} | Get course by ID |
| PUT | /courses/{course_id} | Update course |
| DELETE | /courses/{course_id} | Delete course |

### Student APIs

| Method | Endpoint | Description |
| POST | /students/ | Create a student |
| GET | /students/ | Get all students |
| GET | /students/{student_id} | Get student by ID |
| GET | /courses/{course_id}/students | Get students by course |
| PUT | /students/{student_id} | Update student |
| DELETE | /students/{student_id} | Delete student |
| GET | /my-profile/ | Get logged-in student's profile |

**Note:** Protected endpoints require a valid JWT access token. Admin and Student permissions are enforced according to their roles.

## 8. Authentication Workflow

1. Admin account is created using the admin creation script.
2. Student record is created by the Admin.
3. Student registers using their student ID and registered email.
4. User logs in using email and password.
5. The application verifies the password.
6. A JWT access token is generated.
7. The token is used to access protected endpoints.
8. Role-based authorization controls access to resources.

## 9. Error Handling and Validation

The application implements:

- Input validation using Pydantic.
- Email format validation.
- Unique email and course code constraints.
- Course existence validation before student creation.
- Authentication and authorization checks.
- Database exception handling.
- Transaction rollback when database operations fail.
- Appropriate HTTP status codes.

## 10. Database and SQL Script

The project includes `schema.sql`, which contains the SQL statements for creating the Courses, Students, and Users tables.

The database is managed using SQLite and SQLAlchemy.

## 11. Testing

All API endpoints were tested using FastAPI Swagger UI.

Testing includes:

- Course CRUD operations.
- Student CRUD operations.
- Student-course relationships.
- Admin authentication.
- Student authentication.
- JWT token authorization.
- Role-based access restrictions.
- Student profile access.

## 12. Future Enhancements

- Develop a React-based frontend.
- Add pagination and search functionality.
- Add password reset functionality.
- Implement advanced reporting and analytics.

---

**Developed as an internship assignment project.**
