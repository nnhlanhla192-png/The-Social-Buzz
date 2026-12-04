from fastapi import FastAPI
from backend.schemas import UserRegistration
from backend.security import hash_password
from fastapi import FastAPI, HTTPException
from backend.database import initialize_database, create_user

# Create our application
app = FastAPI(
    title="The Social Buzz API",
    description="Backend API for The Social Buzz platform",
    version="1.0.0"
)
initialize_database()


# Homepage endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to The Social Buzz API!",
        "status": "running"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "The Social Buzz"
    }


@app.post("/register")
def register_user(user: UserRegistration):

    secured_password = hash_password(user.password)

    result = create_user(
        user.full_name,
        user.email,
        secured_password,
        user.account_type
    )

    if not result:
        raise HTTPException(
            status_code=409,
            detail="Email address is already registered."
        )

    return {
        "message": "Registration successful!",
        "full_name": user.full_name,
        "email": user.email,
        "account_type": user.account_type
    }