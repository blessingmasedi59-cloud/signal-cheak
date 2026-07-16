"""Portfolio service for calculations and management"""
from sqlalchemy.orm import Session
from app.models import Portfolio, Position, User
from typing import List, Dict, Any

class PortfolioService:
    """Service for portfolio operations"""
    
    @staticmethod
    def calculate_portfolio_metrics(portfolio: Portfolio) -> Dict[str, float]:
        """Calculate portfolio metrics"""
        if not portfolio.positions:
            return {
                "total_value": portfolio.current_balance,
                "total_return": 0.0,
                "return_percentage": 0.0
            }
        
        total_value = sum(pos.current_value for pos in portfolio.positions)
        total_invested = sum(pos.quantity * pos.entry_price for pos in portfolio.positions)
        total_return = total_value - total_invested
        return_percentage = (total_return / total_invested * 100) if total_invested > 0 else 0.0
        
        return {
            "total_value": total_value,
            "total_return": total_return,
            "return_percentage": return_percentage
        }
    
    @staticmethod
    def update_position_metrics(position: Position) -> None:
        """Update position unrealized gains"""
        position.current_value = position.quantity * position.current_price
        position.unrealized_gain = position.current_value - (position.quantity * position.entry_price)
        position.unrealized_gain_percentage = (
            position.unrealized_gain / (position.quantity * position.entry_price) * 100
            if position.quantity * position.entry_price > 0 else 0.0
        )

portfolio_service = PortfolioService()
