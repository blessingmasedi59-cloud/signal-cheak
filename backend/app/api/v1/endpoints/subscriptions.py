"""Subscription management endpoints"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.models.subscription import Subscription, SubscriptionPlan, PlanType
from app.models.user import User
from app.schemas import SubscriptionResponse, SubscriptionPlanResponse

router = APIRouter()

@router.get("/plans", response_model=list[SubscriptionPlanResponse])
async def get_subscription_plans(db: AsyncSession = Depends(get_db)):
    """
    Get all available subscription plans.
    
    Returns Free, Pro (Monthly/Quarterly/Annual), and Enterprise plans.
    """
    stmt = select(SubscriptionPlan).where(SubscriptionPlan.is_active == True)
    result = await db.execute(stmt)
    plans = result.scalars().all()
    
    return plans

@router.get("/me", response_model=SubscriptionResponse)
async def get_user_subscription(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(None)
):
    """
    Get current user's subscription.
    """
    stmt = select(Subscription).where(Subscription.user_id == current_user.id)
    result = await db.execute(stmt)
    subscription = result.scalars().first()
    
    if not subscription:
        raise HTTPException(status_code=404, detail="No active subscription")
    
    return subscription

@router.get("/check-license/{license_key}")
async def check_license_validity(
    license_key: str,
    db: AsyncSession = Depends(get_db)
):
    """
    Check if a license key is valid.
    
    This endpoint validates license keys and returns subscription details.
    """
    stmt = select(Subscription).where(Subscription.license_key == license_key)
    result = await db.execute(stmt)
    subscription = result.scalars().first()
    
    if not subscription:
        return {"valid": False, "message": "License key not found"}
    
    if not subscription.is_active:
        return {"valid": False, "message": "License key is inactive"}
    
    from datetime import datetime, timezone
    if subscription.expires_at < datetime.now(timezone.utc):
        return {"valid": False, "message": "License key has expired"}
    
    return {
        "valid": True,
        "message": "License key is valid",
        "subscription": subscription
    }

@router.post("/activate-license")
async def activate_license(
    license_key: str,
    device_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(None)
):
    """
    Activate a license key for the current user.
    """
    stmt = select(Subscription).where(
        Subscription.license_key == license_key,
        Subscription.user_id == current_user.id
    )
    result = await db.execute(stmt)
    subscription = result.scalars().first()
    
    if not subscription:
        raise HTTPException(status_code=404, detail="License key not found")
    
    subscription.license_key_activated = True
    await db.commit()
    
    return {"message": "License activated successfully"}
