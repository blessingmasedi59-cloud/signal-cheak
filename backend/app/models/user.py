"""User model"""
from sqlalchemy import Column, String, Boolean, DateTime, Integer, Text
from sqlalchemy.sql import func
from datetime import datetime
from app.core.database import Base

class User(Base):
    """User model"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    username = Column(String(100), unique=True, index=True, nullable=False)
    full_name = Column(String(255), nullable=False)
    hashed_password = Column(String(255), nullable=False)
    profile_picture = Column(String(500), nullable=True)
    
    # User details
    country = Column(String(100), nullable=True)
    preferred_currency = Column(String(3), default="USD", nullable=False)
    investment_experience = Column(String(50), nullable=True)  # beginner, intermediate, advanced
    
    # Account status
    is_active = Column(Boolean, default=False, nullable=False)
    is_verified = Column(Boolean, default=False, nullable=False)
    is_2fa_enabled = Column(Boolean, default=False, nullable=False)
    two_fa_secret = Column(String(255), nullable=True)
    
    # Authentication
    google_id = Column(String(255), nullable=True, unique=True)
    apple_id = Column(String(255), nullable=True, unique=True)
    
    # Email verification
    email_verified_at = Column(DateTime, nullable=True)
    verification_code = Column(String(6), nullable=True)
    verification_code_expires_at = Column(DateTime, nullable=True)
    
    # Password reset
    password_reset_token = Column(String(255), nullable=True)
    password_reset_expires_at = Column(DateTime, nullable=True)
    
    # Notification preferences
    notifications_enabled = Column(Boolean, default=True, nullable=False)
    email_alerts = Column(Boolean, default=True, nullable=False)
    push_alerts = Column(Boolean, default=True, nullable=False)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    last_login = Column(DateTime(timezone=True), nullable=True)
    last_login_ip = Column(String(45), nullable=True)
    
    def __repr__(self):
        return f"<User {self.email}>"
