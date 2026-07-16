"""Authentication endpoints"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.core.security import (
    hash_password, verify_password, create_access_token, create_refresh_token,
    verify_token, generate_verification_code, EmailService
)
from app.core.exceptions import EmailAlreadyExists, InvalidCredentials, InvalidToken
from app.models.user import User
from app.schemas import RegisterRequest, LoginRequest, TokenResponse, RefreshTokenRequest
from datetime import datetime, timedelta, timezone

router = APIRouter()

@router.post("/register", response_model=dict, status_code=201)
async def register(request: RegisterRequest, db: AsyncSession = Depends(get_db)):
    """
    Register a new user account.
    
    - **email**: User email address (must be unique)
    - **username**: Username (must be unique, 3-100 chars)
    - **full_name**: User's full name
    - **password**: Password (minimum 8 characters)
    - **country**: Optional country
    - **investment_experience**: beginner, intermediate, or advanced
    """
    # Check if email exists
    stmt = select(User).where(User.email == request.email)
    result = await db.execute(stmt)
    if result.scalars().first():
        raise EmailAlreadyExists()
    
    # Create user
    verification_code = generate_verification_code()
    user = User(
        email=request.email,
        username=request.username,
        full_name=request.full_name,
        hashed_password=hash_password(request.password),
        country=request.country,
        investment_experience=request.investment_experience,
        verification_code=verification_code,
        verification_code_expires_at=datetime.now(timezone.utc) + timedelta(minutes=10),
        is_active=True
    )
    
    db.add(user)
    await db.commit()
    await db.refresh(user)
    
    # Send verification email
    await EmailService.send_verification_email(user.email, verification_code)
    await EmailService.send_welcome_email(user.email, user.username)
    
    return {
        "message": "Registration successful. Check your email for verification code.",
        "user_id": user.id,
        "email": user.email
    }

@router.post("/verify-email", response_model=dict)
async def verify_email(
    email: str,
    verification_code: str,
    db: AsyncSession = Depends(get_db)
):
    """
    Verify user email with verification code.
    """
    stmt = select(User).where(User.email == email)
    result = await db.execute(stmt)
    user = result.scalars().first()
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    if user.verification_code != verification_code:
        raise HTTPException(status_code=400, detail="Invalid verification code")
    
    if user.verification_code_expires_at < datetime.now(timezone.utc):
        raise HTTPException(status_code=400, detail="Verification code expired")
    
    user.is_verified = True
    user.verification_code = None
    user.verification_code_expires_at = None
    
    await db.commit()
    
    return {"message": "Email verified successfully"}

@router.post("/login", response_model=TokenResponse)
async def login(request: LoginRequest, db: AsyncSession = Depends(get_db)):
    """
    User login endpoint.
    
    Returns access token and refresh token.
    """
    stmt = select(User).where(User.email == request.email)
    result = await db.execute(stmt)
    user = result.scalars().first()
    
    if not user or not verify_password(request.password, user.hashed_password):
        raise InvalidCredentials()
    
    if not user.is_active:
        raise HTTPException(status_code=403, detail="Account is inactive")
    
    # Update last login
    user.last_login = datetime.now(timezone.utc)
    await db.commit()
    
    # Create tokens
    access_token = create_access_token({"sub": str(user.id), "email": user.email})
    refresh_token = create_refresh_token({"sub": str(user.id)})
    
    return TokenResponse(
        access_token=access_token,
        refresh_token=refresh_token,
        expires_in=3600
    )

@router.post("/refresh-token", response_model=TokenResponse)
async def refresh_token(request: RefreshTokenRequest):
    """
    Refresh access token using refresh token.
    """
    payload = verify_token(request.refresh_token)
    if not payload or payload.get("type") != "refresh":
        raise InvalidToken()
    
    user_id = payload.get("sub")
    access_token = create_access_token({"sub": user_id})
    
    return TokenResponse(
        access_token=access_token,
        refresh_token=request.refresh_token,
        expires_in=3600
    )

@router.post("/forgot-password", response_model=dict)
async def forgot_password(
    email: str,
    db: AsyncSession = Depends(get_db)
):
    """
    Initiate password reset process.
    """
    stmt = select(User).where(User.email == email)
    result = await db.execute(stmt)
    user = result.scalars().first()
    
    if not user:
        # Don't reveal if email exists
        return {"message": "If email exists, password reset link has been sent"}
    
    # Generate reset token
    reset_token = create_access_token(
        {"sub": str(user.id), "type": "password_reset"},
        expires_delta=timedelta(hours=1)
    )
    
    user.password_reset_token = reset_token
    user.password_reset_expires_at = datetime.now(timezone.utc) + timedelta(hours=1)
    
    await db.commit()
    
    # Send reset email
    await EmailService.send_password_reset_email(user.email, reset_token)
    
    return {"message": "Password reset link has been sent to your email"}

@router.post("/reset-password", response_model=dict)
async def reset_password(
    reset_token: str,
    new_password: str,
    db: AsyncSession = Depends(get_db)
):
    """
    Reset password using reset token.
    """
    payload = verify_token(reset_token)
    if not payload or payload.get("type") != "password_reset":
        raise InvalidToken()
    
    user_id = int(payload.get("sub"))
    stmt = select(User).where(User.id == user_id)
    result = await db.execute(stmt)
    user = result.scalars().first()
    
    if not user or user.password_reset_token != reset_token:
        raise InvalidToken()
    
    if user.password_reset_expires_at < datetime.now(timezone.utc):
        raise HTTPException(status_code=400, detail="Reset token expired")
    
    user.hashed_password = hash_password(new_password)
    user.password_reset_token = None
    user.password_reset_expires_at = None
    
    await db.commit()
    
    return {"message": "Password has been reset successfully"}
