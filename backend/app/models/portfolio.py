"""Portfolio and holdings models"""
from sqlalchemy import Column, String, Integer, Float, DateTime, ForeignKey, Enum
from sqlalchemy.sql import func
from enum import Enum as PyEnum
from app.core.database import Base

class AssetType(str, PyEnum):
    """Asset types"""
    STOCK = "stock"
    CRYPTO = "crypto"
    ETF = "etf"
    FOREX = "forex"
    COMMODITY = "commodity"

class Portfolio(Base):
    """User portfolio"""
    __tablename__ = "portfolios"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False, index=True)
    
    # Portfolio totals
    total_value = Column(Float, default=0.0, nullable=False)
    total_invested = Column(Float, default=0.0, nullable=False)
    total_gains = Column(Float, default=0.0, nullable=False)
    total_gains_percentage = Column(Float, default=0.0, nullable=False)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    
    def __repr__(self):
        return f"<Portfolio user_id={self.user_id}>"

class Holding(Base):
    """Portfolio holding"""
    __tablename__ = "holdings"
    
    id = Column(Integer, primary_key=True, index=True)
    portfolio_id = Column(Integer, ForeignKey("portfolios.id"), nullable=False, index=True)
    
    # Asset information
    symbol = Column(String(20), nullable=False)
    asset_type = Column(Enum(AssetType), nullable=False)
    name = Column(String(255), nullable=False)
    
    # Quantity and pricing
    quantity = Column(Float, nullable=False)
    average_price = Column(Float, nullable=False)
    current_price = Column(Float, nullable=False)
    
    # P&L
    total_invested = Column(Float, nullable=False)
    current_value = Column(Float, nullable=False)
    gains = Column(Float, nullable=False)
    gains_percentage = Column(Float, nullable=False)
    
    # Timestamps
    purchased_at = Column(DateTime(timezone=True), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    
    def __repr__(self):
        return f"<Holding {self.symbol}>"
