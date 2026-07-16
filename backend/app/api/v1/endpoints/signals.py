"""Signal endpoints"""
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models import Signal, User
from app.schemas import SignalCreateRequest, SignalUpdateRequest, SignalResponse
from app.api.v1.endpoints.users import get_current_user
from typing import List, Optional
from datetime import datetime, timedelta

router = APIRouter()

@router.post("", response_model=SignalResponse)
def create_signal(
    request: SignalCreateRequest,
    token: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Create a new signal"""
    user = get_current_user(token, db)
    
    db_signal = Signal(
        user_id=user.id,
        symbol=request.symbol,
        signal_type=request.signal_type,
        entry_price=request.entry_price,
        exit_price=request.exit_price,
        stop_loss=request.stop_loss,
        take_profit=request.take_profit,
        description=request.description,
        confidence_score=75.0,  # Default confidence
        expires_at=datetime.utcnow() + timedelta(days=30)
    )
    db.add(db_signal)
    db.commit()
    db.refresh(db_signal)
    return db_signal

@router.get("", response_model=List[SignalResponse])
def get_signals(
    token: Optional[str] = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Get user's signals"""
    user = get_current_user(token, db)
    signals = db.query(Signal).filter(
        Signal.user_id == user.id
    ).offset(skip).limit(limit).all()
    return signals

@router.get("/{signal_id}", response_model=SignalResponse)
def get_signal(
    signal_id: int,
    token: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Get signal by ID"""
    user = get_current_user(token, db)
    signal = db.query(Signal).filter(
        Signal.id == signal_id,
        Signal.user_id == user.id
    ).first()
    if not signal:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Signal not found"
        )
    return signal

@router.put("/{signal_id}", response_model=SignalResponse)
def update_signal(
    signal_id: int,
    request: SignalUpdateRequest,
    token: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Update signal"""
    user = get_current_user(token, db)
    signal = db.query(Signal).filter(
        Signal.id == signal_id,
        Signal.user_id == user.id
    ).first()
    if not signal:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Signal not found"
        )
    
    if request.exit_price is not None:
        signal.exit_price = request.exit_price
    if request.stop_loss is not None:
        signal.stop_loss = request.stop_loss
    if request.take_profit is not None:
        signal.take_profit = request.take_profit
    if request.status is not None:
        signal.status = request.status
    if request.description is not None:
        signal.description = request.description
    
    db.commit()
    db.refresh(signal)
    return signal

@router.delete("/{signal_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_signal(
    signal_id: int,
    token: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Delete signal"""
    user = get_current_user(token, db)
    signal = db.query(Signal).filter(
        Signal.id == signal_id,
        Signal.user_id == user.id
    ).first()
    if not signal:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Signal not found"
        )
    
    db.delete(signal)
    db.commit()
