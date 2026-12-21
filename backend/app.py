
from fastapi import FastAPI
from pydantic import BaseModel
from detector import analyze_url

app = FastAPI(
    title="AI-CyberShield",
    description="Cybersecurity Detection API",
    version="1.0.0"
)

class URLRequest(BaseModel):
    url: str

@app.get("/")
def home():
    return {
        "message": "Welcome to AI-CyberShield",
        "status": "Backend is running"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/analyze-url")
def check_url(data: URLRequest):
    return analyze_url(data.url)
