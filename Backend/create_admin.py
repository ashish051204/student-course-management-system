
from database import SessionLocal
from models import Users
from auth import hash_password

db = SessionLocal()

try:
    print("Create Admin Account")

    username = input("Enter admin username: ")
    email = input("Enter admin email: ")
    password = input("Enter admin password: ")

    existing_user = db.query(Users).filter(
        (Users.username == username) |
        (Users.email == email)
    ).first()

    if existing_user:
        print("Username or email already exists")

    else:
        admin = Users(
            username=username,
            email=email,
            hashed_password=hash_password(password),
            role="admin",
            student_id=None
        )

        db.add(admin)
        db.commit()

        print("Admin account created successfully!")

except Exception as e:
    db.rollback()
    print("Error:", e)

finally:
    db.close()
