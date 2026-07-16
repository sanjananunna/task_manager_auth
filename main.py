from fastapi import FastAPI

from database import Base, engine
import models

from auth import router as auth_router
from tasks import router as task_router

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Task Manager API",
    version="1.0.0"
)

app.include_router(auth_router)
app.include_router(task_router)


@app.get("/")
def home():
    return {
        "message": "Task Manager API is Running Successfully"
    }