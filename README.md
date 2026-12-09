# Student and Course Management System

A backend application developed using **Python, FastAPI, SQLAlchemy, and SQLite** to manage students, courses, and user authentication with role-based access control (RBAC).

## 1. Project Overview

The Student and Course Management System provides REST APIs to manage student records and their associated courses.

The application supports two user roles:

- **Admin:** Can create, view, update, and delete courses and student records.
- **Student:** Can view their own profile and associated course information.

JWT-based authentication secures protected API endpoints.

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
| python-dotenv | Environment variable management |
| Swagger UI | API documentation and testing |

## 3. Project Features

### Course Management
- Add new courses.
- Retrieve all courses.
- Retrieve a course by ID.
- Update course details.
- Delete courses.
- Prevent deletion of courses with enrolled students.

### Student Management
- Add students with course assignment.
- Retrieve all students with course information.
- Retrieve students enrolled in a specific course.
- Retrieve student details by ID.
- Update student details and course assignment.
- Delete student records.

### Authentication and Authorization
- Student registration.
- Admin account creation.
- Login using email and password.
- JWT access token generation.
- Secure password hashing.
- Role-based API access.
- Students can only view their own information.

## 4. Project Structure

```text
student-course-management-system/
│
├── main.py
├── database.py
├── models.py
├── schemas.py
├── auth.py
├── create_admin.py
│
├── schema.sql
├── requirements.txt
├── README.md
├── .gitignore
│
└── .env                  # Created locally; not committed to Git
```

## 5. Database Design

The application uses SQLite with three main tables.

### Courses Table

| Column | Data Type | Constraint |
|---|---|---|
| course_id | INTEGER | Primary Key, Auto Increment |
| course_name | VARCHAR(255) | NOT NULL |
| course_code | VARCHAR(50) | UNIQUE, NOT NULL |
| course_duration | INTEGER | NOT NULL |

### Students Table

| Column | Data Type | Constraint |
|---|---|---|
| student_id | INTEGER | Primary Key, Auto Increment |
| name | VARCHAR(255) | NOT NULL |
| email | VARCHAR(255) | UNIQUE, NOT NULL |
| course_id | INTEGER | Foreign Key, NOT NULL |

### Users Table

| Column | Data Type | Constraint |
|---|---|---|
| user_id | INTEGER | Primary Key, Auto Increment |
| username | VARCHAR(255) | UNIQUE, NOT NULL |
| email | VARCHAR(255) | UNIQUE, NOT NULL |
| hashed_password | VARCHAR(255) | NOT NULL |
| role | VARCHAR(50) | NOT NULL |
| student_id | INTEGER | UNIQUE, Nullable, Foreign Key |

### Database Relationships

- One course can have multiple students.
- Each student belongs to one course.
- A student user account is linked to a student record.
- The `users` table stores authentication details and user roles.

## 6. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/ashish051204/student-course-management-system.git
```

Navigate into the project directory:

```bash
cd student-course-management-system
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows:**

```powershell
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root directory.

Add a securely generated secret key:

```env
SECRET_KEY=your_generated_secret_key
```

Generate a random key using:

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Do not upload the `.env` file to GitHub.

### Step 5: Initialize the Database

Run the following command to create the database tables:

```bash
python -c "from database import Base, engine; import models; Base.metadata.create_all(bind=engine)"
```

### Step 6: Create the Admin Account

```bash
python create_admin.py
```

Enter the admin username, email, and password when prompted.

### Step 7: Run the Application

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

**http://127.0.0.1:8000/docs**

### Authentication APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | `/register/` | Register a student |
| POST | `/login/` | Login and generate JWT token |

### Course APIs

| Method | Endpoint | Description | Access |
|---|---|---|---|
| POST | `/courses/` | Create a course | Admin |
| GET | `/courses/` | Get all courses | Admin / Student |
| GET | `/courses/{course_id}` | Get course by ID | Admin / Student |
| PUT | `/courses/{course_id}` | Update course | Admin |
| DELETE | `/courses/{course_id}` | Delete course | Admin |

### Student APIs

| Method | Endpoint | Description | Access |
|---|---|---|---|
| POST | `/students/` | Create a student | Admin |
| GET | `/students/` | Get all students | Admin |
| GET | `/students/{student_id}` | Get student by ID | Admin / Own Student Record |
| GET | `/courses/{course_id}/students` | Get students by course | Admin |
| PUT | `/students/{student_id}` | Update student | Admin |
| DELETE | `/students/{student_id}` | Delete student | Admin |
| GET | `/my-profile/` | Get logged-in student's profile | Student |

**Note:** Protected endpoints require a valid JWT access token. Access is controlled according to the authenticated user's role.

## 8. Authentication Workflow

1. Admin account is created using the admin creation script.
2. Admin creates a student record and assigns a course.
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

The project includes `schema.sql`, which contains SQL statements for creating the Courses, Students, and Users tables.

The database is managed using SQLite and SQLAlchemy.

The application creates the database tables automatically using SQLAlchemy metadata during initialization.

## 11. Testing

API endpoints were tested using FastAPI Swagger UI.

Testing includes:

- Course CRUD operations.
- Student CRUD operations.
- Student-course relationships.
- Admin authentication.
- Student authentication.
- JWT token authorization.
- Role-based access restrictions.
- Student profile access.
- Invalid input and error handling.

## 12. Future Enhancements

- Develop a React-based frontend.
- Add pagination and search functionality.
- Add password reset functionality.
- Implement advanced reporting and analytics.

---

**Developed as an internship assignment project.**
