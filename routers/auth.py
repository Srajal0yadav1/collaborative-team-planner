from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
from typing import Optional
from pydantic import BaseModel

import database, models, auth

router = APIRouter(tags=["Authentication"])

class UserCreate(BaseModel):
    username: str
    password: str
    role: Optional[str] = "User"

@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(user: UserCreate, db: Session = Depends(database.get_db)):
    existing_user = db.query(models.User).filter(models.User.Username == user.username).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Username already registered")

    hashed_password = auth.get_password_hash(user.password)

    new_user = models.User(
        Username=user.username,
        PasswordHash=hashed_password,
        UserRole=user.role 
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return {"message": "User created successfully", "user_id": new_user.UserID}

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(database.get_db)):
    # 1. Check User
    user = auth.authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # 2. Create Token
    # FIX: We removed the broken "expires_delta" line. 
    # The auth.create_access_token function will automatically use the default time from config.
    access_token = auth.create_access_token(
        data={"sub": user.Username, "role": user.UserRole, "id": user.UserID}
    )
    
    # 3. Return Token
    return {
        "access_token": access_token, 
        "token_type": "bearer", 
        "role": user.UserRole,
        "username": user.Username
    }