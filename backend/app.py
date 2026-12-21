
from fastapi import FastAPI

app = FastAPI(
    title="AI-CyberShield",
    description="AI Based Cybersecurity Application",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to AI-CyberShield",
        "status": "Backend is running"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
