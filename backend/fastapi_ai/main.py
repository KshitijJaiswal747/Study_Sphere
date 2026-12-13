"""Study_Sphere AI microservice entry point."""
from fastapi import FastAPI

app = FastAPI(
    title="Study_Sphere AI Service",
    description="AI services for the Study_Sphere learning platform",
    version="0.1.0",
)


@app.get("/")
def root():
    return {
        "project": "Study_Sphere",
        "message": "AI service is running",
    }


@app.get("/health")
def health():
    return {"status": "healthy"}
