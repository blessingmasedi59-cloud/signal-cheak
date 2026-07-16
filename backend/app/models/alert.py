"""Alert models"""
from sqlalchemy import Column, String, Integer, Float, DateTime, ForeignKey, Enum, Boolean
from sqlalchemy.sql import func
from enum import Enum as PyEnum
from app.core.database import Base

class AlertType(str, PyEnum):
    """Alert types"""
    PRICE_ABOVE = "price_above"
    PRICE_BELOW = "price_below"
    PERCENTAGE_CHANGE = "percentage_change"
    VOLUME_SPIKE = "volume_spike"
    INDICATOR_SIGNAL = "indicator_signal"
    NEWS = "news"

class PriceAlert(Base):
    """Price alert"""
    __tablename__ = "price_alerts"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    
    # Alert configuration
    symbol = Column(String(20), nullable=False)
    asset_type = Column(String(20), nullable=False)  # stock, crypto, forex, etf, commodity
    alert_type = Column(Enum(AlertType), nullable=False)
    
    # Alert trigger
    trigger_value = Column(Float, nullable=False)
    current_value = Column(Float, nullable=False)
    
    # Status
    is_active = Column(Boolean, default=True, nullable=False)
    triggered = Column(Boolean, default=False, nullable=False)
    triggered_at = Column(DateTime(timezone=True), nullable=True)
    
    # Notification preferences
    notify_email = Column(Boolean, default=True, nullable=False)
    notify_push = Column(Boolean, default=True, nullable=False)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    expires_at = Column(DateTime(timezone=True), nullable=True)
    
    def __repr__(self):
        return f"<PriceAlert {self.symbol}>"
