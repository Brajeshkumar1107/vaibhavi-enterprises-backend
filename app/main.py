
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.authorization import router as authorization_router

app = FastAPI(
    title="Vaibhavi Enterprises API",
    description="Coal Delivery Authorization Letter Generator",
    version="1.0.0"
)

# Allow React frontend to communicate with FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register Authorization PDF Generator API
app.include_router(authorization_router)


@app.get("/")
def home():
    return {
        "message": "Vaibhavi Enterprises Backend is running successfully"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
