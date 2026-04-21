from datetime import datetime, timedelta
from passlib.context import CryptContext
from jose import jwt, JWTError
from fastapi import Depends, HTTPException, status
# 1. CHANGE IMPORT HERE:
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials 
from sqlalchemy.orm import Session
from database import get_db
from models import User
import config

# Setup
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# 2. CHANGE SECURITY SCHEME HERE:
# Old: oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")
# New: Uses HTTPBearer for a simple "Paste Token" box in Swagger
security = HTTPBearer()

# --- UTILITIES ---
def verify_password(plain_password, hashed_password):
    result = pwd_context.verify(plain_password, hashed_password)
    print(f"DEBUG: Password Check -> Input: '{plain_password}' vs Hash: '{hashed_password[:10]}...' -> Match: {result}")
    return result

def get_password_hash(password):
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: timedelta = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=config.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, config.SECRET_KEY, algorithm=config.ALGORITHM)

# --- AUTHENTICATE USER ---
def authenticate_user(db: Session, username: str, password: str):
    print(f"DEBUG: Looking for user '{username}' in database...")
    user = db.query(User).filter(User.Username == username).first()
    
    if not user:
        print("DEBUG: User NOT found in database.")
        return False
    
    print(f"DEBUG: User found (ID: {user.UserID}). Checking password...")
    if not verify_password(password, user.PasswordHash):
        print("DEBUG: Password mismatch!")
        return False
    
    print("DEBUG: Authentication Successful!")
    return user

# --- DEPENDENCY: Get Current User ---
# 3. CHANGE DEPENDENCY HERE:
# Accepts 'credentials' object instead of a raw string
def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security), db: Session = Depends(get_db)):
    
    # Extract the actual token string from the Bearer object
    token = credentials.credentials
    
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, config.SECRET_KEY, algorithms=[config.ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
        
    user = db.query(User).filter(User.Username == username).first()
    if user is None:
        raise credentials_exception
    return user