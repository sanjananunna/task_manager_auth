from pydantic import BaseModel
from datetime import datetime


# ==========================
# User Schemas
# ==========================

class UserCreate(BaseModel):
    full_name: str
    email: str
    password: str


class UserLogin(BaseModel):
    email: str
    password: str


class UserResponse(BaseModel):
    id: int
    full_name: str
    email: str
    created_at: datetime

    class Config:
        from_attributes = True


# ==========================
# JWT Token Schema
# ==========================

class Token(BaseModel):
    access_token: str
    token_type: str


# ==========================
# Task Schemas
# ==========================

class TaskBase(BaseModel):
    title: str
    description: str
    status: str


class TaskCreate(TaskBase):
    pass


class TaskUpdate(TaskBase):
    pass


class TaskResponse(TaskBase):
    id: int
    user_id: int

    class Config:
        from_attributes = True