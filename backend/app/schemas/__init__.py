"""Pydantic schemas for request/response validation"""
from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime
from app.models.signal import SignalType, SignalStatus
from app.models.alert import AlertType

# User Schemas
class UserRegisterRequest(BaseModel):
    """User registration request"""
    email: EmailStr
    username: str = Field(..., min_length=3, max_length=100)
    password: str = Field(..., min_length=8)
    full_name: Optional[str] = None

class UserLoginRequest(BaseModel):
    """User login request"""
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    """Token response"""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"

class UserResponse(BaseModel):
    """User response"""
    id: int
    email: str
    username: str
    full_name: Optional[str]
    is_active: bool
    is_verified: bool
    bio: Optional[str]
    profile_image: Optional[str]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class UserUpdateRequest(BaseModel):
    """User update request"""
    full_name: Optional[str] = None
    bio: Optional[str] = None
    profile_image: Optional[str] = None

# Signal Schemas
class SignalCreateRequest(BaseModel):
    """Signal creation request"""
    symbol: str = Field(..., min_length=1, max_length=50)
    signal_type: SignalType
    entry_price: float = Field(..., gt=0)
    exit_price: Optional[float] = None
    stop_loss: Optional[float] = None
    take_profit: Optional[float] = None
    description: Optional[str] = None

class SignalUpdateRequest(BaseModel):
    """Signal update request"""
    exit_price: Optional[float] = None
    stop_loss: Optional[float] = None
    take_profit: Optional[float] = None
    status: Optional[SignalStatus] = None
    description: Optional[str] = None

class SignalResponse(BaseModel):
    """Signal response"""
    id: int
    user_id: int
    symbol: str
    signal_type: SignalType
    status: SignalStatus
    entry_price: float
    exit_price: Optional[float]
    stop_loss: Optional[float]
    take_profit: Optional[float]
    confidence_score: float
    description: Optional[str]
    analysis: Optional[str]
    is_active: bool
    created_at: datetime
    updated_at: datetime
    expires_at: Optional[datetime]
    
    class Config:
        from_attributes = True

# Portfolio Schemas
class PortfolioCreateRequest(BaseModel):
    """Portfolio creation request"""
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    initial_balance: float = Field(..., gt=0)

class PortfolioUpdateRequest(BaseModel):
    """Portfolio update request"""
    name: Optional[str] = None
    description: Optional[str] = None
    current_balance: Optional[float] = None

class PortfolioResponse(BaseModel):
    """Portfolio response"""
    id: int
    user_id: int
    name: str
    description: Optional[str]
    initial_balance: float
    current_balance: float
    total_return: float
    return_percentage: float
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# Position Schemas
class PositionResponse(BaseModel):
    """Position response"""
    id: int
    portfolio_id: int
    symbol: str
    quantity: float
    entry_price: float
    current_price: float
    current_value: float
    unrealized_gain: float
    unrealized_gain_percentage: float
    is_open: bool
    opened_at: datetime
    closed_at: Optional[datetime]
    
    class Config:
        from_attributes = True

# Alert Schemas
class AlertCreateRequest(BaseModel):
    """Alert creation request"""
    symbol: str = Field(..., min_length=1, max_length=50)
    alert_type: AlertType
    title: str = Field(..., min_length=1, max_length=255)
    message: Optional[str] = None
    threshold: Optional[float] = None

class AlertResponse(BaseModel):
    """Alert response"""
    id: int
    user_id: int
    symbol: str
    alert_type: AlertType
    title: str
    message: Optional[str]
    threshold: Optional[float]
    current_value: Optional[float]
    is_triggered: bool
    is_read: bool
    created_at: datetime
    triggered_at: Optional[datetime]
    
    class Config:
        from_attributes = True

# Analysis Schemas
class SignalAnalysisRequest(BaseModel):
    """Signal analysis request"""
    symbol: str = Field(..., min_length=1, max_length=50)
    timeframe: str = Field(default="daily")
    lookback_days: int = Field(default=30, ge=1, le=365)

class SignalAnalysisResponse(BaseModel):
    """Signal analysis response"""
    symbol: str
    signal_type: SignalType
    confidence_score: float
    analysis: str
    entry_price: Optional[float]
    stop_loss: Optional[float]
    take_profit: Optional[float]
    recommendation: str
