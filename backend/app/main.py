from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import router

app = FastAPI(
    title="Q-MedComm Backend",
    description="Quantum-Secure Medical Data Transmission System",
    version="1.0.0"
)

# CORS (needed for frontend later)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # change later for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API routes
app.include_router(router, prefix="/api")


# Health check endpoint
@app.get("/")
def root():
    return {
        "message": "Q-MedComm Backend Running",
        "status": "OK"
    }