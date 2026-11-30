
from fastapi import FastAPI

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
