from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import get_settings
from .database import engine, Base
from .routers import (
    members_router,
    packages_router,
    payments_router,
    staff_router,
    staff_attendance_router,
    leads_router,
    enquiries_router,
    appointments_router,
    finance_router,
)

# Create database tables
Base.metadata.create_all(bind=engine)

settings = get_settings()

app = FastAPI(
    title="GymPro API",
    description="FastAPI backend for GymPro gym management system",
    version="1.0.0",
)

# Configure CORS
origins = [origin.strip() for origin in settings.cors_origins.split(",")]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(members_router)
app.include_router(packages_router)
app.include_router(payments_router)
app.include_router(staff_router)
app.include_router(staff_attendance_router)
app.include_router(leads_router)
app.include_router(enquiries_router)
app.include_router(appointments_router)
app.include_router(finance_router)


@app.get("/")
def root():
    return {"message": "GymPro API is running", "docs": "/docs"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=settings.host, port=settings.port)
