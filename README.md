# Student and Course Management System

A full-stack Student and Course Management System developed using **Python, FastAPI, SQLAlchemy, SQLite, HTML, CSS, and JavaScript**.

The application manages students, courses, and user authentication with Role-Based Access Control (RBAC).

## 1. Project Overview

The Student and Course Management System provides REST APIs and a web-based interface to manage student records and their associated courses.

The application supports two user roles:

- **Admin:** Can create, view, update, and delete courses and student records.
- **Student:** Can view their own profile and assigned course information.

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
| HTML5 | Frontend structure |
| CSS3 | Frontend styling |
| JavaScript | Frontend functionality |
| Swagger UI | API documentation and testing |
| Git & GitHub | Version control |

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
- Admin account creation.
- Student registration.
- Login using email and password.
- JWT access token generation.
- Secure password hashing.
- Role-based API access.
- Students can only view their own information.

### Frontend
- Admin login and dashboard.
- Student registration and login.
- Course management interface.
- Student management interface.
- Student profile dashboard.
- Responsive user interface.

## 4. Project Structure

```text
student-course-management-system/
│
├── Backend/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── auth.py
│   ├── create_admin.py
│   ├── schema.sql
│   ├── requirements.txt
│   └── .gitignore
│
├── Frontend/
│   ├── index.html
│   ├── styles.css
│   ├── app.js
│   └── README-FRONTEND.txt
│
├── README.md
└── .gitignore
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
- The Users table stores authentication details and user roles.

## 6. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/ashish051204/student-course-management-system.git
```

Navigate into the project directory:

```bash
cd student-course-management-system
```

### Step 2: Navigate to Backend

```bash
cd Backend
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows:**

```powershell
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Configure Environment Variables

If your backend uses environment variables, create a `.env` file inside the `Backend` folder.

```env
SECRET_KEY=your_generated_secret_key
```

Generate a secure random key using:

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Keep `.env` private and never commit it to GitHub.

### Step 6: Initialize the Database

Run:

```bash
python -c "from database import Base, engine; import models; Base.metadata.create_all(bind=engine)"
```

### Step 7: Create the Admin Account

```bash
python create_admin.py
```

Enter the Admin username, email, and password when prompted.

### Step 8: Run the Backend

```bash
python -m uvicorn main:app --reload
```

Backend URL:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

## 7. Frontend Setup

1. Open the project in VS Code.
2. Open the `Frontend` folder.
3. Open `index.html`.
4. Run it using the VS Code Live Server extension.

The frontend normally runs at:

```text
http://127.0.0.1:5500
```

Make sure the FastAPI backend is running before using the frontend.

## 8. Login Credentials (Demo)

The following credentials are provided for demonstration and testing purposes only.

### Admin Login

| Field | Value |
|---|---|
| Role | Admin |
| Email | om@example.com |
| Password | Pass@123 |

The Admin account must be created using `create_admin.py` with these credentials.

### Student Login

| Field | Value |
|---|---|
| Role | Student |
| Email | ashish@example.com |
| Password | Pass@123 |

**Important:** The Student login works only after the Admin has created the student record and assigned a course, and the student has completed registration using the matching email and Student ID.

These are demo credentials, not production credentials. Change them before sharing a public deployment.

## 9. Authentication and Registration Workflow

The application follows an Admin-first registration workflow.

### Step 1: Admin Login
- The Admin account is created using the `create_admin.py` script.
- The Admin logs in using their email and password.
- After successful authentication, the Admin dashboard is displayed.

### Step 2: Admin Adds a Student
- The Admin opens the Student Management section.
- The Admin enters the student's name and email.
- The Admin selects an available course.
- The system generates a unique Student ID.
- The student record and assigned course are stored in the database.

### Step 3: Student Receives Student ID
- The Admin shares the generated Student ID with the student.
- The student uses this ID to register an account.

### Step 4: Student Registration
- The student opens the registration page.
- Enters the Student ID provided by the Admin.
- Enters the same email address registered by the Admin.
- Chooses a username and password.
- The backend validates the Student ID and email against the existing student record.
- If validation succeeds, the Student login account is created.

### Step 5: Student Login
- The student logs in using their registered email and password.
- The system identifies the Student role.
- The Student Dashboard is displayed.

### Step 6: Student Dashboard
The student can:
- View personal details.
- View their assigned course.
- View course information.

Students cannot create or modify their own course assignments. Course assignment and reassignment are managed by the Admin.

### Security and Validation
- Students cannot register without an existing student record.
- Registration email must match the email stored in the student record.
- Each student can create only one login account.
- Passwords are securely hashed before storage.
- JWT authentication protects authorized endpoints.
- Admin and Student permissions are enforced through role-based access control.

## 10. API Documentation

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

## 11. Error Handling and Validation

The application implements:

- Input validation using Pydantic.
- Email format validation.
- Unique email and course code constraints.
- Course existence validation before student creation.
- Authentication and authorization checks.
- Database exception handling.
- Transaction rollback when database operations fail.
- Appropriate HTTP status codes.

## 12. Database and SQL Script

The project includes `schema.sql`, which contains SQL statements for creating the Courses, Students, and Users tables.

The database is managed using SQLite and SQLAlchemy.

The application creates database tables using SQLAlchemy metadata during initialization.

## 13. Testing

API endpoints were tested using FastAPI Swagger UI and the frontend.

Testing includes:

- Course CRUD operations.
- Student CRUD operations.
- Student-course relationships.
- Admin authentication.
- Student registration.
- Student authentication.
- JWT token authorization.
- Role-based access restrictions.
- Student profile access.
- Invalid input and error handling.

## 14. Future Enhancements

- Add pagination and search functionality.
- Add password reset functionality.
- Implement advanced reporting and analytics.
- Improve frontend functionality and user experience.

---

**Developed as a full-stack internship assignment project.**