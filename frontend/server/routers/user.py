# user.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
import crud
from database import get_session
from schemas import UserCreate, UserLogin, UserResponse, Token
import jwt, os
from datetime import datetime, timedelta
from dotenv import load_dotenv
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi import Security



load_dotenv()

# ===== Routers =====
auth_router = APIRouter(prefix="/auth", tags=["auth"])
user_router = APIRouter(prefix="/users", tags=["users"])

# ===== JWT CONFIG =====
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=15))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

# ===== AUTH ROUTES =====
@auth_router.post("/register", response_model=UserResponse)
def create_user_route(user: UserCreate, db: Session = Depends(get_session)):
    if crud.get_user_by_email(db, user.email):
        raise HTTPException(status_code=400, detail="Email already registered")
    db_user = crud.create_user(db, user)
    return UserResponse.from_orm(db_user)  # <-- convert SQLModel to Pydantic

@auth_router.post("/login", response_model=Token)
def login_route(user: UserLogin, db: Session = Depends(get_session)):
    db_user = crud.authenticate_user(db, user.email, user.password)
    if not db_user:
        raise HTTPException(status_code=401, detail="Incorrect email or password")
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    token = create_access_token({"sub": db_user.email}, access_token_expires)
    return {"access_token": token, "token_type": "bearer"}

# ===== USER CRUD ROUTES =====
@user_router.get("/", response_model=List[UserResponse])
def read_users_route(db: Session = Depends(get_session)):
    users = crud.get_all_users(db)
    return [UserResponse.from_orm(u) for u in users]  # <-- convert each User

@user_router.delete("/{user_id}")
def delete_user_route(user_id: int, db: Session = Depends(get_session)):
    if not crud.delete_user(db, user_id):
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "User deleted successfully"}

@user_router.put("/{user_id}", response_model=UserResponse)
def update_user_route(user_id: int, user: UserCreate, db: Session = Depends(get_session)):
    updated_user = crud.update_user(db, user_id, user)
    if not updated_user:
        raise HTTPException(status_code=404, detail="User not found")
    return UserResponse.from_orm(updated_user)  # <-- convert SQLModel to Pydantic



# security JWT token

security = HTTPBearer()

def get_current_user(credentials: HTTPAuthorizationCredentials = Security(security)):
    token = credentials.credentials
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email = payload.get("sub")
        if not email:
            raise HTTPException(status_code=401, detail="Invalid token payload")
        return email
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")

# then protect routes, e.g.:
@user_router.get("/", response_model=List[UserResponse])
def read_users_route(
    db: Session = Depends(get_session),
    current_user_email: str = Depends(get_current_user)  # <-- require JWT
):
    users = crud.get_all_users(db)
    return [UserResponse.from_orm(u) for u in users]
