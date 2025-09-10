from sqlmodel import Session
from models import User
from schemas import UserCreate
from utils import hash_password, verify_password





def create_user(session: Session, user: UserCreate) -> User:
    db_user = User(
        name=user.name,
        email=user.email,
        password=hash_password(user.password)
    )
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user

def get_user_by_email(session: Session, email: str) -> User | None:
    return session.query(User).filter(User.email == email).first()

def authenticate_user(session: Session, email: str, password: str) -> User | None:
    user = get_user_by_email(session, email)
    if not user:
        return None
    if not verify_password(password, user.password):
        return None
    return user




# Get all users
def get_all_users(db: Session):
    return db.query(User).all()

# Delete user by id
def delete_user(db: Session, user_id: int):
    user = db.query(User).filter(User.id == user_id).first()
    if user:
        db.delete(user)
        db.commit()
        return True
    return False

# Update user by id
def update_user(db: Session, user_id: int, user_data: UserCreate):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return None
    user.name = user_data.name
    user.email = user_data.email
    user.password = hash_password(user_data.password)
    db.commit()
    db.refresh(user)
    return user

