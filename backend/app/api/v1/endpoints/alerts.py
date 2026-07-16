"""Alert management endpoints"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.models.alert import PriceAlert
from app.models.user import User
from app.schemas import CreateAlertRequest, AlertResponse

router = APIRouter()

@router.get("/", response_model=list[AlertResponse])
async def get_alerts(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(None)
):
    """
    Get all price alerts for the user.
    """
    stmt = select(PriceAlert).where(PriceAlert.user_id == current_user.id)
    result = await db.execute(stmt)
    alerts = result.scalars().all()
    
    return alerts

@router.post("/", response_model=AlertResponse, status_code=201)
async def create_alert(
    request: CreateAlertRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(None)
):
    """
    Create a new price alert.
    
    Users can set alerts for price changes, percentage changes, volume spikes, etc.
    """
    alert = PriceAlert(
        user_id=current_user.id,
        symbol=request.symbol,
        asset_type=request.asset_type,
        alert_type=request.alert_type,
        trigger_value=request.trigger_value,
        current_value=request.trigger_value,
        notify_email=request.notify_email,
        notify_push=request.notify_push
    )
    
    db.add(alert)
    await db.commit()
    await db.refresh(alert)
    
    return alert

@router.get("/{alert_id}", response_model=AlertResponse)
async def get_alert(
    alert_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(None)
):
    """
    Get specific alert details.
    """
    stmt = select(PriceAlert).where(
        PriceAlert.id == alert_id,
        PriceAlert.user_id == current_user.id
    )
    result = await db.execute(stmt)
    alert = result.scalars().first()
    
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
    
    return alert

@router.delete("/{alert_id}")
async def delete_alert(
    alert_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(None)
):
    """
    Delete an alert.
    """
    stmt = select(PriceAlert).where(
        PriceAlert.id == alert_id,
        PriceAlert.user_id == current_user.id
    )
    result = await db.execute(stmt)
    alert = result.scalars().first()
    
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
    
    await db.delete(alert)
    await db.commit()
    
    return {"message": "Alert deleted"}

@router.put("/{alert_id}", response_model=AlertResponse)
async def update_alert(
    alert_id: int,
    request: CreateAlertRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(None)
):
    """
    Update an existing alert.
    """
    stmt = select(PriceAlert).where(
        PriceAlert.id == alert_id,
        PriceAlert.user_id == current_user.id
    )
    result = await db.execute(stmt)
    alert = result.scalars().first()
    
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
    
    alert.trigger_value = request.trigger_value
    alert.alert_type = request.alert_type
    alert.notify_email = request.notify_email
    alert.notify_push = request.notify_push
    
    await db.commit()
    await db.refresh(alert)
    
    return alert
