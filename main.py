from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import models
from database import engine

# Import the routers
from routers import events, auth 

# Create Tables (if they don't exist)
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# --- CORS CONFIGURATION (Frontend Connection) ---
origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- INCLUDE ROUTERS ---
# This connects the /events and /register endpoints to the app
app.include_router(auth.router)
app.include_router(events.router)

@app.get("/")
def read_root():
    return {"message": "Planner API is running!"}



































# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware
# from database import engine, Base
# from routers import users, events

# # Initialize Tables
# Base.metadata.create_all(bind=engine)

# app = FastAPI()

# # Enable CORS for React
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["http://localhost:3000"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# # Include Routers
# app.include_router(users.router)
# app.include_router(events.router)

# @app.get("/")
# def root():
#     return {"message": "Planner API is running properly!"}











# from fastapi import FastAPI, Depends, HTTPException, status
# from fastapi.middleware.cors import CORSMiddleware
# from sqlalchemy import Column, Integer, String
# from sqlalchemy.orm import Session
# from pydantic import BaseModel
# from passlib.context import CryptContext
# from jose import JWTError, jwt
# from datetime import datetime, timedelta
# from database import Base, engine, get_db

# # --- CONFIGURATION ---
# SECRET_KEY = "my_super_secret_key" # In a real app, hide this in an .env file
# ALGORITHM = "HS256"
# ACCESS_TOKEN_EXPIRE_MINUTES = 60

# # --- APP SETUP ---
# # Create tables if they don't exist (failsafe)
# Base.metadata.create_all(bind=engine)

# app = FastAPI()

# # Security: Password Hashing
# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# # Enable CORS (Allows React on port 3000 to talk to Python on port 8000)
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["http://localhost:3000"], 
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# # --- DATABASE MODELS (Matching your SQL Tables) ---
# class User(Base):
#     __tablename__ = "Users"
#     UserID = Column(Integer, primary_key=True, index=True)
#     Username = Column(String(50), unique=True, index=True)
#     PasswordHash = Column(String(255))
#     UserRole = Column(String(20)) # Matches your renamed column

# # --- PYDANTIC SCHEMAS (Data Validation) ---
# class UserRegister(BaseModel):
#     username: str
#     password: str
#     role: str 

# class UserLogin(BaseModel):
#     username: str
#     password: str

# class Token(BaseModel):
#     access_token: str
#     token_type: str
#     role: str

# # --- HELPER FUNCTIONS ---
# def verify_password(plain_password, hashed_password):
#     return pwd_context.verify(plain_password, hashed_password)

# def get_password_hash(password):
#     return pwd_context.hash(password)

# def create_access_token(data: dict):
#     to_encode = data.copy()
#     expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
#     to_encode.update({"exp": expire})
#     return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

# # --- API ENDPOINTS ---

# @app.post("/register", status_code=status.HTTP_201_CREATED)
# def register(user: UserRegister, db: Session = Depends(get_db)):
#     # 1. Check if user already exists
#     db_user = db.query(User).filter(User.Username == user.username).first()
#     if db_user:
#         raise HTTPException(status_code=400, detail="Username already registered")
    
#     # 2. Hash the password
#     hashed_password = get_password_hash(user.password)
    
#     # 3. Save to DB
#     new_user = User(
#         Username=user.username, 
#         PasswordHash=hashed_password, 
#         UserRole=user.role
#     )
#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)
    
#     return {"message": f"User {user.username} created successfully"}

# @app.post("/login", response_model=Token)
# def login(user: UserLogin, db: Session = Depends(get_db)):
#     # 1. Find user by username
#     db_user = db.query(User).filter(User.Username == user.username).first()
    
#     # 2. Verify password
#     if not db_user or not verify_password(user.password, db_user.PasswordHash):
#         raise HTTPException(status_code=401, detail="Invalid credentials")
    
#     # 3. Generate Token
#     access_token = create_access_token(data={"sub": db_user.Username, "role": db_user.UserRole})
    
#     return {
#         "access_token": access_token, 
#         "token_type": "bearer", 
#         "role": db_user.UserRole
#     }