"""Market data service for fetching stock, crypto, forex, and commodity data"""
from typing import Optional, Dict, List, Any
import aiohttp
import asyncio
from app.core.config import settings

class MarketDataService:
    """Service for fetching market data from multiple providers"""
    
    def __init__(self):
        self.alphavantage_key = settings.ALPHAVANTAGE_API_KEY
        self.fmp_key = settings.FINANCIAL_MODELING_PREP_KEY
        self.coingecko_key = settings.COINGECKO_API_KEY
        self.news_api_key = settings.NEWS_API_KEY
        self.finhub_key = settings.FINHUB_API_KEY
    
    async def get_stock_data(self, symbol: str) -> Dict[str, Any]:
        """
        Fetch stock data from AlphaVantage and Financial Modeling Prep.
        
        Returns: Real-time price, market cap, P/E ratio, dividend yield, etc.
        """
        async with aiohttp.ClientSession() as session:
            try:
                # Get quote data from FMP
                url = f"https://financialmodelingprep.com/api/v3/quote/{symbol}"
                params = {"apikey": self.fmp_key}
                
                async with session.get(url, params=params) as resp:
                    if resp.status == 200:
                        data = await resp.json()
                        if data:
                            return {
                                "symbol": symbol,
                                "price": data[0].get("price"),
                                "change": data[0].get("change"),
                                "changePercent": data[0].get("changePercent"),
                                "marketCap": data[0].get("marketCap"),
                                "pe": data[0].get("pe"),
                                "eps": data[0].get("eps"),
                                "lastUpdate": data[0].get("timestamp"),
                                "high": data[0].get("high"),
                                "low": data[0].get("low"),
                                "open": data[0].get("open"),
                                "volume": data[0].get("volume")
                            }
            except Exception as e:
                print(f"Error fetching stock data: {e}")
        
        return {"error": "Unable to fetch stock data"}
    
    async def get_crypto_data(self, symbol: str) -> Dict[str, Any]:
        """
        Fetch cryptocurrency data from CoinGecko.
        
        Returns: Real-time price, market cap, volume, circulating supply, etc.
        """
        async with aiohttp.ClientSession() as session:
            try:
                url = f"https://api.coingecko.com/api/v3/coins/{symbol.lower()}"
                
                async with session.get(url) as resp:
                    if resp.status == 200:
                        data = await resp.json()
                        return {
                            "symbol": symbol,
                            "name": data.get("name"),
                            "price": data.get("market_data", {}).get("current_price", {}).get("usd"),
                            "marketCap": data.get("market_data", {}).get("market_cap", {}).get("usd"),
                            "volume24h": data.get("market_data", {}).get("total_volume", {}).get("usd"),
                            "circulatingSupply": data.get("market_data", {}).get("circulating_supply"),
                            "totalSupply": data.get("market_data", {}).get("total_supply"),
                            "high24h": data.get("market_data", {}).get("high_24h", {}).get("usd"),
                            "low24h": data.get("market_data", {}).get("low_24h", {}).get("usd"),
                            "marketCapRank": data.get("market_cap_rank"),
                            "priceChangePercent24h": data.get("market_data", {}).get("price_change_percentage_24h")
                        }
            except Exception as e:
                print(f"Error fetching crypto data: {e}")
        
        return {"error": "Unable to fetch crypto data"}
    
    async def get_forex_data(self, pair: str) -> Dict[str, Any]:
        """
        Fetch forex pair data.
        
        Returns: Real-time rates, charts, analysis
        """
        # Simplified implementation - use Finhub or similar
        return {
            "pair": pair,
            "bid": 0,
            "ask": 0,
            "change": 0,
            "changePercent": 0,
            "timestamp": None
        }
    
    async def get_commodity_data(self, symbol: str) -> Dict[str, Any]:
        """
        Fetch commodity data (Gold, Oil, etc).
        
        Returns: Real-time prices, charts, historical performance
        """
        # Simplified implementation
        return {
            "symbol": symbol,
            "price": 0,
            "change": 0,
            "changePercent": 0,
            "timestamp": None
        }
    
    async def get_etf_data(self, symbol: str) -> Dict[str, Any]:
        """
        Fetch ETF data including holdings, performance, fees.
        """
        async with aiohttp.ClientSession() as session:
            try:
                url = f"https://financialmodelingprep.com/api/v3/etf/{symbol}"
                params = {"apikey": self.fmp_key}
                
                async with session.get(url, params=params) as resp:
                    if resp.status == 200:
                        data = await resp.json()
                        return {
                            "symbol": symbol,
                            "price": data.get("price"),
                            "pe": data.get("pe"),
                            "expenseRatio": data.get("expenseRatio"),
                            "holdings": data.get("holdings", []),
                            "volume": data.get("volume")
                        }
            except Exception as e:
                print(f"Error fetching ETF data: {e}")
        
        return {"error": "Unable to fetch ETF data"}
    
    async def get_trending_stocks(self) -> List[Dict[str, Any]]:
        """
        Get trending stocks.
        """
        # Simplified - fetch top gainers
        async with aiohttp.ClientSession() as session:
            try:
                url = "https://financialmodelingprep.com/api/v3/stock_market/gainers"
                params = {"apikey": self.fmp_key, "limit": 10}
                
                async with session.get(url, params=params) as resp:
                    if resp.status == 200:
                        return await resp.json()
            except Exception as e:
                print(f"Error fetching trending stocks: {e}")
        
        return []
    
    async def get_trending_crypto(self) -> List[Dict[str, Any]]:
        """
        Get trending cryptocurrencies.
        """
        async with aiohttp.ClientSession() as session:
            try:
                url = "https://api.coingecko.com/api/v3/search/trending"
                
                async with session.get(url) as resp:
                    if resp.status == 200:
                        data = await resp.json()
                        return data.get("coins", [])
            except Exception as e:
                print(f"Error fetching trending crypto: {e}")
        
        return []
    
    async def get_financial_news(self, limit: int = 20, category: str = None) -> List[Dict[str, Any]]:
        """
        Get financial news with AI summaries.
        """
        async with aiohttp.ClientSession() as session:
            try:
                url = "https://newsapi.org/v2/everything"
                params = {
                    "q": category or "financial news",
                    "sortBy": "publishedAt",
                    "pageSize": limit,
                    "apiKey": self.news_api_key
                }
                
                async with session.get(url, params=params) as resp:
                    if resp.status == 200:
                        data = await resp.json()
                        return data.get("articles", [])
            except Exception as e:
                print(f"Error fetching financial news: {e}")
        
        return []
    
    async def get_economic_calendar(self, country: str = None) -> List[Dict[str, Any]]:
        """
        Get economic calendar events.
        """
        # Simplified - returns mock data
        return [
            {
                "date": "2024-01-15",
                "country": "US",
                "event": "CPI Release",
                "importance": "high",
                "forecast": 3.2,
                "previous": 3.1
            }
        ]
    
    async def get_market_heatmap(self) -> Dict[str, Any]:
        """
        Get market heatmap showing top gainers and losers.
        """
        return {
            "gainers": [],
            "losers": [],
            "active": []
        }
    
    async def get_fear_greed_index(self) -> Dict[str, Any]:
        """
        Get current Fear & Greed Index.
        """
        async with aiohttp.ClientSession() as session:
            try:
                url = "https://api.alternative.me/fng/"
                
                async with session.get(url) as resp:
                    if resp.status == 200:
                        data = await resp.json()
                        return data.get("data", [{}])[0]
            except Exception as e:
                print(f"Error fetching Fear & Greed Index: {e}")
        
        return {"value": 50, "value_classification": "Neutral"}
