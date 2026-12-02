from fastapi import FastAPI
from backend.schemas import UserRegistration
from backend.security import hash_password

# Create our application
app = FastAPI(
    title="The Social Buzz API",
    description="Backend API for The Social Buzz platform",
    version="1.0.0"
)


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


# User registration endpoint
@app.post("/register")
def register_user(user: UserRegistration):
    secured_password = hash_password(user.password)


    return {
        "message": "Registration information received successfully!",
        "user": {
            "full_name": user.full_name,
            "email": user.email,
            "account_type": user.account_type
        },
         "password_secured": secured_password != user.password
    }
