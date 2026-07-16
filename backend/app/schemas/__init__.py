"""Pydantic schemas for API requests and responses"""
from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime

# Auth Schemas
class RegisterRequest(BaseModel):
    """User registration request"""
    email: EmailStr
    username: str = Field(..., min_length=3, max_length=100)
    full_name: str = Field(..., min_length=2, max_length=255)
    password: str = Field(..., min_length=8)
    country: Optional[str] = None
    investment_experience: Optional[str] = None

class LoginRequest(BaseModel):
    """User login request"""
    email: EmailStr
    password: str
    device_id: Optional[str] = None

class TokenResponse(BaseModel):
    """Token response"""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int

class RefreshTokenRequest(BaseModel):
    """Refresh token request"""
    refresh_token: str

# User Schemas
class UserResponse(BaseModel):
    """User response"""
    id: int
    email: str
    username: str
    full_name: str
    profile_picture: Optional[str]
    country: Optional[str]
    preferred_currency: str
    investment_experience: Optional[str]
    is_verified: bool
    is_2fa_enabled: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

class UpdateUserRequest(BaseModel):
    """Update user request"""
    full_name: Optional[str] = None
    country: Optional[str] = None
    preferred_currency: Optional[str] = None
    investment_experience: Optional[str] = None
    email_alerts: Optional[bool] = None
    push_alerts: Optional[bool] = None

# Subscription Schemas
class SubscriptionPlanResponse(BaseModel):
    """Subscription plan response"""
    id: int
    name: str
    plan_type: str
    price: float
    currency: str
    billing_period_days: int
    max_watchlists: int
    max_alerts: int
    max_devices: int
    advanced_indicators: bool
    paper_trading: bool
    priority_support: bool
    
    class Config:
        from_attributes = True

class SubscriptionResponse(BaseModel):
    """Subscription response"""
    id: int
    license_key: str
    license_key_activated: bool
    started_at: datetime
    expires_at: datetime
    is_active: bool
    plan: SubscriptionPlanResponse
    
    class Config:
        from_attributes = True

# Payment Schemas
class InitiatePaymentRequest(BaseModel):
    """Initiate payment request"""
    plan_id: int
    payment_provider: str  # stripe, paypal, apple_pay, google_pay
    coupon_code: Optional[str] = None

class PaymentResponse(BaseModel):
    """Payment response"""
    id: int
    amount: float
    currency: str
    status: str
    provider: str
    created_at: datetime
    
    class Config:
        from_attributes = True

# Portfolio Schemas
class PortfolioResponse(BaseModel):
    """Portfolio response"""
    id: int
    total_value: float
    total_invested: float
    total_gains: float
    total_gains_percentage: float
    
    class Config:
        from_attributes = True

class HoldingResponse(BaseModel):
    """Holding response"""
    id: int
    symbol: str
    asset_type: str
    name: str
    quantity: float
    current_price: float
    current_value: float
    gains: float
    gains_percentage: float
    
    class Config:
        from_attributes = True

# Watchlist Schemas
class WatchlistResponse(BaseModel):
    """Watchlist response"""
    id: int
    name: str
    description: Optional[str]
    is_default: bool
    
    class Config:
        from_attributes = True

class CreateWatchlistRequest(BaseModel):
    """Create watchlist request"""
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None

class AddWatchlistItemRequest(BaseModel):
    """Add watchlist item request"""
    symbol: str = Field(..., min_length=1, max_length=20)
    asset_type: str  # stock, crypto, forex, etf, commodity
    name: str
    notes: Optional[str] = None

# Alert Schemas
class CreateAlertRequest(BaseModel):
    """Create alert request"""
    symbol: str
    asset_type: str
    alert_type: str  # price_above, price_below, etc
    trigger_value: float
    notify_email: bool = True
    notify_push: bool = True

class AlertResponse(BaseModel):
    """Alert response"""
    id: int
    symbol: str
    asset_type: str
    alert_type: str
    trigger_value: float
    is_active: bool
    triggered: bool
    
    class Config:
        from_attributes = True
