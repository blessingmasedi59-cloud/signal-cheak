"""Trading and paper trading models"""
from sqlalchemy import Column, String, Integer, Float, DateTime, ForeignKey, Enum, Text, Boolean
from sqlalchemy.sql import func
from enum import Enum as PyEnum
from app.core.database import Base

class TradeType(str, PyEnum):
    """Trade types"""
    BUY = "buy"
    SELL = "sell"

class TradeStatus(str, PyEnum):
    """Trade statuses"""
    PENDING = "pending"
    EXECUTED = "executed"
    CANCELLED = "cancelled"

class Trade(Base):
    """Paper trading record"""
    __tablename__ = "trades"
    
    id = Column(Integer, primary_key=True, index=True)
    portfolio_id = Column(Integer, ForeignKey("portfolios.id"), nullable=False, index=True)
    
    # Trade details
    symbol = Column(String(20), nullable=False)
    asset_type = Column(String(20), nullable=False)  # stock, crypto, forex, etf, commodity
    trade_type = Column(Enum(TradeType), nullable=False)
    
    # Trade pricing
    quantity = Column(Float, nullable=False)
    price = Column(Float, nullable=False)
    commission = Column(Float, default=0.0, nullable=False)
    total_value = Column(Float, nullable=False)
    
    # Trade orders
    stop_loss = Column(Float, nullable=True)
    take_profit = Column(Float, nullable=True)
    
    # Status
    status = Column(Enum(TradeStatus), default=TradeStatus.PENDING, nullable=False)
    executed_at = Column(DateTime(timezone=True), nullable=True)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    
    def __repr__(self):
        return f"<Trade {self.trade_type} {self.symbol}>"

class TradeJournal(Base):
    """Trading journal entry"""
    __tablename__ = "trade_journals"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    trade_id = Column(Integer, ForeignKey("trades.id"), nullable=True)
    
    # Journal entry
    title = Column(String(255), nullable=False)
    entry = Column(Text, nullable=False)
    rating = Column(Integer, nullable=True)  # 1-5 stars
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    
    def __repr__(self):
        return f"<TradeJournal {self.title}>"
