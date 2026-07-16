"""Subscription and licensing models"""
from sqlalchemy import Column, String, Integer, Boolean, DateTime, Float, ForeignKey, Enum
from sqlalchemy.sql import func
from enum import Enum as PyEnum
from datetime import datetime
from app.core.database import Base

class PlanType(str, PyEnum):
    """Subscription plan types"""
    FREE = "free"
    PRO_MONTHLY = "pro_monthly"
    PRO_QUARTERLY = "pro_quarterly"
    PRO_ANNUAL = "pro_annual"
    ENTERPRISE = "enterprise"

class SubscriptionPlan(Base):
    """Subscription plan configuration"""
    __tablename__ = "subscription_plans"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    plan_type = Column(Enum(PlanType), nullable=False, unique=True, index=True)
    
    # Pricing
    price = Column(Float, nullable=False)  # USD
    currency = Column(String(3), default="USD", nullable=False)
    billing_period_days = Column(Integer, nullable=False)  # 30, 90, 365
    
    # Features
    max_watchlists = Column(Integer, default=5, nullable=False)
    max_alerts = Column(Integer, default=10, nullable=False)
    max_devices = Column(Integer, default=1, nullable=False)
    ai_analysis_requests = Column(Integer, default=50, nullable=False)
    advanced_indicators = Column(Boolean, default=False, nullable=False)
    paper_trading = Column(Boolean, default=False, nullable=False)
    priority_support = Column(Boolean, default=False, nullable=False)
    
    # Status
    is_active = Column(Boolean, default=True, nullable=False)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    
    def __repr__(self):
        return f"<SubscriptionPlan {self.name}>"

class Subscription(Base):
    """User subscription"""
    __tablename__ = "subscriptions"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    plan_id = Column(Integer, ForeignKey("subscription_plans.id"), nullable=False)
    
    # License information
    license_key = Column(String(50), unique=True, index=True, nullable=False)
    license_key_activated = Column(Boolean, default=False, nullable=False)
    
    # Subscription dates
    started_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    expires_at = Column(DateTime(timezone=True), nullable=False)
    renew_at = Column(DateTime(timezone=True), nullable=True)
    cancelled_at = Column(DateTime(timezone=True), nullable=True)
    
    # Status
    is_active = Column(Boolean, default=True, nullable=False)
    auto_renew = Column(Boolean, default=True, nullable=False)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    
    def __repr__(self):
        return f"<Subscription user_id={self.user_id}>"
