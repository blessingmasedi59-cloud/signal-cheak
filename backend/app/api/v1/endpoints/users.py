"""User management endpoints"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.schemas import UserResponse, UpdateUserRequest

router = APIRouter()

async def get_current_user(db: AsyncSession = Depends(get_db), token: str = None) -> User:
    """Get current authenticated user"""
    if not token:
        raise HTTPException(status_code=401, detail="Not authenticated")
    from app.core.security import verify_token
    payload = verify_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid token")
    
    user_id = int(payload.get("sub"))
    stmt = select(User).where(User.id == user_id)
    result = await db.execute(stmt)
    user = result.scalars().first()
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return user

@router.get("/me", response_model=UserResponse)
async def get_current_user_info(
    current_user: User = Depends(get_current_user)
):
    """
    Get current authenticated user information.
    """
    return current_user

@router.put("/me", response_model=UserResponse)
async def update_user(
    request: UpdateUserRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Update current user information.
    """
    if request.full_name:
        current_user.full_name = request.full_name
    if request.country:
        current_user.country = request.country
    if request.preferred_currency:
        current_user.preferred_currency = request.preferred_currency
    if request.investment_experience:
        current_user.investment_experience = request.investment_experience
    if request.email_alerts is not None:
        current_user.email_alerts = request.email_alerts
    if request.push_alerts is not None:
        current_user.push_alerts = request.push_alerts
    
    await db.commit()
    await db.refresh(current_user)
    
    return current_user

@router.get("/profile/{user_id}", response_model=UserResponse)
async def get_user_profile(
    user_id: int,
    db: AsyncSession = Depends(get_db)
):
    """
    Get public user profile information.
    """
    stmt = select(User).where(User.id == user_id)
    result = await db.execute(stmt)
    user = result.scalars().first()
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return user
