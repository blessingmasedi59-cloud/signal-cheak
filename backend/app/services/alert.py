"""Alert service for alert management"""
from sqlalchemy.orm import Session
from app.models import Alert, AlertType, User
from datetime import datetime
from typing import List

class AlertService:
    """Service for alert operations"""
    
    @staticmethod
    def check_alert_trigger(alert: Alert, current_value: float) -> bool:
        """Check if alert should be triggered"""
        if alert.is_triggered:
            return False
        
        if alert.alert_type == AlertType.PRICE:
            if alert.threshold and current_value >= alert.threshold:
                alert.is_triggered = True
                alert.triggered_at = datetime.utcnow()
                alert.current_value = current_value
                return True
        
        return False
    
    @staticmethod
    def mark_as_read(alert: Alert) -> None:
        """Mark alert as read"""
        alert.is_read = True
    
    @staticmethod
    def get_unread_alerts(db: Session, user_id: int) -> List[Alert]:
        """Get unread alerts for user"""
        return db.query(Alert).filter(
            Alert.user_id == user_id,
            Alert.is_read == False
        ).all()

alert_service = AlertService()
