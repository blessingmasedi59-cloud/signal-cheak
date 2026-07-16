"""Signal AI Service Integration"""
import httpx
from typing import Optional, Dict, Any
from app.core.config import settings
from app.models.signal import SignalType
import logging

logger = logging.getLogger(__name__)

class SignalAIService:
    """Service for Signal AI API integration"""
    
    def __init__(self):
        self.base_url = settings.SIGNAL_AI_BASE_URL
        self.api_key = settings.SIGNAL_AI_API_KEY
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
    
    async def analyze_symbol(self, symbol: str, timeframe: str = "daily", lookback_days: int = 30) -> Dict[str, Any]:
        """Analyze a stock symbol using Signal AI service"""
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                payload = {
                    "symbol": symbol,
                    "timeframe": timeframe,
                    "lookback_days": lookback_days
                }
                response = await client.post(
                    f"{self.base_url}/analyze",
                    json=payload,
                    headers=self.headers
                )
                response.raise_for_status()
                return response.json()
        except Exception as e:
            logger.error(f"Error analyzing symbol {symbol}: {str(e)}")
            return self._get_default_analysis(symbol)
    
    async def get_signal_recommendation(self, symbol: str) -> Dict[str, Any]:
        """Get signal recommendation from AI service"""
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.get(
                    f"{self.base_url}/signal/{symbol}",
                    headers=self.headers
                )
                response.raise_for_status()
                return response.json()
        except Exception as e:
            logger.error(f"Error getting signal for {symbol}: {str(e)}")
            return self._get_default_signal(symbol)
    
    async def get_technical_indicators(self, symbol: str, timeframe: str = "daily") -> Dict[str, Any]:
        """Get technical indicators from AI service"""
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.get(
                    f"{self.base_url}/technical/{symbol}",
                    params={"timeframe": timeframe},
                    headers=self.headers
                )
                response.raise_for_status()
                return response.json()
        except Exception as e:
            logger.error(f"Error getting technical indicators for {symbol}: {str(e)}")
            return {}
    
    def _get_default_analysis(self, symbol: str) -> Dict[str, Any]:
        """Return default analysis when API fails"""
        return {
            "symbol": symbol,
            "signal_type": "hold",
            "confidence_score": 50.0,
            "analysis": "Unable to retrieve analysis at this time",
            "entry_price": None,
            "stop_loss": None,
            "take_profit": None
        }
    
    def _get_default_signal(self, symbol: str) -> Dict[str, Any]:
        """Return default signal when API fails"""
        return {
            "symbol": symbol,
            "signal_type": "hold",
            "confidence_score": 50.0,
            "recommendation": "Data unavailable"
        }

# Singleton instance
signal_ai_service = SignalAIService()
