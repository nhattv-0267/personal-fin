
from fastapi.security import OAuth2PasswordBearer
from fastapi import Request, Depends, HTTPException, status
from fastapi import APIRouter
from sqlalchemy.orm import Session
from app.schemas.user import UserCreate, UserLogin, UserOut, Token, UserForgotPassword, UserChangePassword
from app.db.session import SessionLocal, get_db
from app.db.models import User
from passlib.context import CryptContext
from jose import jwt, JWTError
from datetime import datetime, timedelta
from typing import Optional
from app.core.config import SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/users/login")

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    import sys
    print(f"[DEBUG get_current_user] token: {token}", file=sys.stderr)
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        print(f"[DEBUG get_current_user] payload: {payload}", file=sys.stderr)
        user_id: str = payload.get("sub")
        if user_id is None:
            print("[DEBUG get_current_user] user_id is None", file=sys.stderr)
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token",
                headers={"WWW-Authenticate": "Bearer"},
            )
    except JWTError as e:
        print(f"[DEBUG get_current_user] JWTError: {e}", file=sys.stderr)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    user = db.query(User).filter(User.id == int(user_id)).first()
    if user is None:
        print(f"[DEBUG get_current_user] user not found in DB: {user_id}", file=sys.stderr)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

router = APIRouter(prefix="/users", tags=["users"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM), expire

def create_refresh_token(data: dict, expires_delta: Optional[timedelta] = None):
    # Refresh token mặc định 7 ngày
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(days=7))
    to_encode.update({"exp": expire, "type": "refresh"})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM), expire

@router.post("/register", response_model=UserOut)
def register(user_in: UserCreate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == user_in.email).first()
    if user:
        raise HTTPException(status_code=400, detail="Email already registered")
    hashed_password = get_password_hash(user_in.password)
    new_user = User(email=user_in.email, password_hash=hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.post("/login", response_model=Token)
def login(user_in: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == user_in.email).first()
    if not user or not verify_password(user_in.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Incorrect email or password")
    access_token, expired_at = create_access_token(data={"sub": str(user.id), "email": user.email})
    refresh_token, _ = create_refresh_token(data={"sub": str(user.id), "email": user.email})
    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer",
        "expired_at": expired_at,
    }

# Endpoint để refresh access token
from fastapi import Body
@router.post("/refresh-token", response_model=Token)
def refresh_token(refresh_token: str = Body(...), db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(refresh_token, SECRET_KEY, algorithms=[ALGORITHM])
        if payload.get("type") != "refresh":
            raise HTTPException(status_code=401, detail="Invalid refresh token")
        user_id = payload.get("sub")
        email = payload.get("email")
        user = db.query(User).filter(User.id == int(user_id), User.email == email).first()
        if not user:
            raise HTTPException(status_code=401, detail="User not found")
        access_token, expired_at = create_access_token(data={"sub": str(user.id), "email": user.email})
        new_refresh_token, _ = create_refresh_token(data={"sub": str(user.id), "email": user.email})
        return {
            "access_token": access_token,
            "refresh_token": new_refresh_token,
            "token_type": "bearer",
            "expired_at": expired_at,
        }
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid refresh token")

from app.db.session import SessionLocal, get_db
def forgot_password(data: UserForgotPassword, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == data.email).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    # TODO: Gửi email reset password (giả lập)
    return {"message": "Password reset instructions sent (simulated)"}

@router.post("/forgot-password")
def forgot_password(data: UserForgotPassword, db: Session = Depends(get_db)):
    # Dummy: always return success for test/demo
    return {"message": "Password reset instructions sent (simulated)"}

@router.post("/change-password")
def change_password(data: UserChangePassword, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    if not user or not verify_password(data.old_password, user.password_hash):
        raise HTTPException(status_code=401, detail="Incorrect old password")
    user.password_hash = get_password_hash(data.new_password)
    db.commit()
    return {"message": "Password changed successfully"}

@router.get("/me", response_model=UserOut)
def get_me(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
