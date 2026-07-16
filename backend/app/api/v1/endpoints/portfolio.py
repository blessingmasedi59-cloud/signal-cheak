"""Portfolio management endpoints"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.models.portfolio import Portfolio, Holding
from app.models.user import User
from app.schemas import PortfolioResponse, HoldingResponse

router = APIRouter()

async def get_current_user(db: AsyncSession = Depends(get_db)) -> User:
    """Get current user (simplified for example)"""
    # In production, this would extract from JWT token
    pass

@router.get("/", response_model=PortfolioResponse)
async def get_portfolio(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get user's portfolio summary.
    """
    stmt = select(Portfolio).where(Portfolio.user_id == current_user.id)
    result = await db.execute(stmt)
    portfolio = result.scalars().first()
    
    if not portfolio:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    
    return portfolio

@router.get("/holdings", response_model=list[HoldingResponse])
async def get_holdings(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get all holdings in portfolio.
    """
    stmt = select(Holding).join(Portfolio).where(
        Portfolio.user_id == current_user.id
    )
    result = await db.execute(stmt)
    holdings = result.scalars().all()
    
    return holdings

@router.get("/holdings/{holding_id}", response_model=HoldingResponse)
async def get_holding(
    holding_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get specific holding details.
    """
    stmt = select(Holding).where(
        Holding.id == holding_id
    ).join(Portfolio).where(Portfolio.user_id == current_user.id)
    
    result = await db.execute(stmt)
    holding = result.scalars().first()
    
    if not holding:
        raise HTTPException(status_code=404, detail="Holding not found")
    
    return holding

@router.get("/performance")
async def get_portfolio_performance(
    period: str = "all",  # day, week, month, year, all
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get portfolio performance over time period.
    
    Returns daily, weekly, monthly, yearly or all-time performance.
    """
    # Implementation would fetch historical data
    return {
        "period": period,
        "performance": {
            "gains": 0,
            "gains_percentage": 0,
            "data_points": []
        }
    }

@router.get("/asset-allocation")
async def get_asset_allocation(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get portfolio asset allocation breakdown.
    """
    stmt = select(Holding).join(Portfolio).where(
        Portfolio.user_id == current_user.id
    )
    result = await db.execute(stmt)
    holdings = result.scalars().all()
    
    # Calculate allocation
    allocation = {}
    total = sum(h.current_value for h in holdings) or 1
    
    for holding in holdings:
        percentage = (holding.current_value / total) * 100
        allocation[holding.symbol] = {
            "value": holding.current_value,
            "percentage": percentage,
            "asset_type": holding.asset_type
        }
    
    return allocation
