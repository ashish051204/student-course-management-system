CAMPUSFLOW FRONTEND (HTML, CSS, JAVASCRIPT)

1. Keep this folder named `frontend` inside your existing project.
2. Start FastAPI:
   python -m uvicorn main:app --reload
3. Open this folder in VS Code and run index.html with the Live Server extension.
   Typical URL: http://127.0.0.1:5500

REQUIRED CORS CHANGE IN BACKEND:
Your main.py needs CORS enabled. Add this import:
from fastapi.middleware.cors import CORSMiddleware

Immediately after app = FastAPI(...), add:

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "http://127.0.0.1:5501"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

If Live Server uses a different port, add that exact origin. Restart FastAPI.

API URL:
At the top of app.js, change API_BASE if your backend URL is different.

LOGIN:
- Admin uses credentials created by create_admin.py.
- Student uses registered email and password.
- Admin must create a student record before the student can register.
- Student registration email must match the student record email.

SECURITY NOTE:
This assignment frontend stores the JWT in localStorage. For production systems, prefer secure HttpOnly cookies and additional security controls.
