from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models
import schemas
from passlib.context import CryptContext
from oauth2 import create_access_token

router = APIRouter(tags=["Authentication"])

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


@router.post("/register", response_model=schemas.UserResponse, status_code=201)
def register(user_data: schemas.UserCreate, db: Session = Depends(get_db)):

    # check if email already exists
    existing = db.query(models.User).filter(models.User.email == user_data.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    # hash the password
    hashed = pwd_context.hash(user_data.password)

    # create user object
    new_user = models.User(
        email=user_data.email,
        username=user_data.username,
        password=hashed
    )

    # save to database
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


@router.post("/login", response_model=schemas.TokenResponse)
def login(credentials: schemas.LoginRequest, db: Session = Depends(get_db)):

    # find user by email
    user = db.query(models.User).filter(models.User.email == credentials.email).first()

    # check user exists and password is correct
    if not user or not pwd_context.verify(credentials.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid email or password")

    # create token
    token = create_access_token(data={"sub": user.email})

    return {"access_token": token, "token_type": "bearer"}
