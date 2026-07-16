"""Paper trading endpoints"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from datetime import datetime, timezone

from app.core.database import get_db
from app.models.trade import Trade, TradeStatus, TradeType, TradeJournal
from app.models.portfolio import Portfolio
from app.models.user import User

router = APIRouter()

class CreateTradeRequest:
    symbol: str
    asset_type: str
    trade_type: str  # buy, sell
    quantity: float
    price: float
    stop_loss: float = None
    take_profit: float = None

@router.post("/", status_code=201)
async def create_trade(
    request: CreateTradeRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(None)
):
    """
    Create a paper trade.
    
    Paper trading allows users to practice trading without real money.
    """
    # Get user portfolio
    stmt = select(Portfolio).where(Portfolio.user_id == current_user.id)
    result = await db.execute(stmt)
    portfolio = result.scalars().first()
    
    if not portfolio:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    
    # Create trade
    trade = Trade(
        portfolio_id=portfolio.id,
        symbol=request.symbol,
        asset_type=request.asset_type,
        trade_type=TradeType(request.trade_type),
        quantity=request.quantity,
        price=request.price,
        commission=0,  # Could calculate commission
        total_value=request.quantity * request.price,
        stop_loss=request.stop_loss,
        take_profit=request.take_profit,
        status=TradeStatus.PENDING
    )
    
    db.add(trade)
    await db.commit()
    await db.refresh(trade)
    
    return trade

@router.get("/{trade_id}")
async def get_trade(
    trade_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(None)
):
    """
    Get trade details.
    """
    stmt = select(Trade).join(Portfolio).where(
        Trade.id == trade_id,
        Portfolio.user_id == current_user.id
    )
    result = await db.execute(stmt)
    trade = result.scalars().first()
    
    if not trade:
        raise HTTPException(status_code=404, detail="Trade not found")
    
    return trade

@router.post("/{trade_id}/execute")
async def execute_trade(
    trade_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(None)
):
    """
    Execute a pending trade.
    """
    stmt = select(Trade).join(Portfolio).where(
        Trade.id == trade_id,
        Portfolio.user_id == current_user.id
    )
    result = await db.execute(stmt)
    trade = result.scalars().first()
    
    if not trade:
        raise HTTPException(status_code=404, detail="Trade not found")
    
    if trade.status != TradeStatus.PENDING:
        raise HTTPException(status_code=400, detail="Trade cannot be executed")
    
    trade.status = TradeStatus.EXECUTED
    trade.executed_at = datetime.now(timezone.utc)
    
    await db.commit()
    
    return {"message": "Trade executed successfully", "trade": trade}

@router.post("/{trade_id}/cancel")
async def cancel_trade(
    trade_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(None)
):
    """
    Cancel a pending trade.
    """
    stmt = select(Trade).join(Portfolio).where(
        Trade.id == trade_id,
        Portfolio.user_id == current_user.id
    )
    result = await db.execute(stmt)
    trade = result.scalars().first()
    
    if not trade:
        raise HTTPException(status_code=404, detail="Trade not found")
    
    if trade.status != TradeStatus.PENDING:
        raise HTTPException(status_code=400, detail="Trade cannot be cancelled")
    
    trade.status = TradeStatus.CANCELLED
    await db.commit()
    
    return {"message": "Trade cancelled"}

@router.get("/history")
async def get_trade_history(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(None),
    limit: int = 50
):
    """
    Get trade history.
    """
    stmt = select(Trade).join(Portfolio).where(
        Portfolio.user_id == current_user.id
    ).order_by(Trade.created_at.desc()).limit(limit)
    
    result = await db.execute(stmt)
    trades = result.scalars().all()
    
    return trades
