from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


# ─── USER ───────────────────────────────────────────
class UserCreate(BaseModel):
    email: EmailStr
    username: str
    password: str

class UserResponse(BaseModel):
    id: int
    email: str
    username: str

    class Config:
        from_attributes = True


# ─── AUTH ───────────────────────────────────────────
class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


# ─── CATEGORY ───────────────────────────────────────
class CategoryCreate(BaseModel):
    name: str

class CategoryResponse(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True


# ─── POST ───────────────────────────────────────────
class PostCreate(BaseModel):
    title: str
    content: str
    published: bool = True
    category_id: Optional[int] = None

class PostResponse(BaseModel):
    id: int
    title: str
    content: str
    published: bool
    created_at: datetime
    owner: UserResponse
    category: Optional[CategoryResponse] = None

    class Config:
        from_attributes = True


# ─── COMMENT ────────────────────────────────────────
class CommentCreate(BaseModel):
    content: str

class CommentResponse(BaseModel):
    id: int
    content: str
    created_at: datetime
    user: UserResponse

    class Config:
        from_attributes = True