"""Market data endpoints"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.services.market_service import MarketDataService

router = APIRouter()

market_service = MarketDataService()

@router.get("/stocks/{symbol}")
async def get_stock_data(symbol: str):
    """
    Get stock data for a specific symbol.
    
    Supports NYSE, NASDAQ, JSE, LSE, and other major exchanges.
    Returns real-time data including price, market cap, P/E ratio, etc.
    """
    try:
        data = await market_service.get_stock_data(symbol)
        return data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/crypto/{symbol}")
async def get_crypto_data(symbol: str):
    """
    Get cryptocurrency data for a specific symbol.
    
    Supports Bitcoin, Ethereum, and thousands of other cryptocurrencies.
    Returns real-time data including price, market cap, volume, etc.
    """
    try:
        data = await market_service.get_crypto_data(symbol)
        return data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/forex/{pair}")
async def get_forex_data(pair: str):
    """
    Get forex data for a currency pair.
    
    Returns real-time rates, charts, and analysis.
    """
    try:
        data = await market_service.get_forex_data(pair)
        return data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/commodities/{symbol}")
async def get_commodity_data(symbol: str):
    """
    Get commodity data (Gold, Oil, etc.).
    
    Returns real-time prices, charts, and historical performance.
    """
    try:
        data = await market_service.get_commodity_data(symbol)
        return data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/etf/{symbol}")
async def get_etf_data(symbol: str):
    """
    Get ETF data including holdings, performance, and fees.
    """
    try:
        data = await market_service.get_etf_data(symbol)
        return data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/trending/stocks")
async def get_trending_stocks():
    """
    Get trending stocks.
    """
    try:
        data = await market_service.get_trending_stocks()
        return data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/trending/crypto")
async def get_trending_crypto():
    """
    Get trending cryptocurrencies.
    """
    try:
        data = await market_service.get_trending_crypto()
        return data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/news")
async def get_financial_news(limit: int = 20, category: str = None):
    """
    Get latest financial news with AI summaries.
    
    - **limit**: Number of articles to return
    - **category**: Filter by category (stocks, crypto, forex, etc)
    """
    try:
        data = await market_service.get_financial_news(limit, category)
        return data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/economic-calendar")
async def get_economic_calendar(country: str = None):
    """
    Get economic calendar events.
    
    - **country**: Filter by country code
    """
    try:
        data = await market_service.get_economic_calendar(country)
        return data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/market-heatmap")
async def get_market_heatmap():
    """
    Get market heatmap showing top gainers and losers.
    """
    try:
        data = await market_service.get_market_heatmap()
        return data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/fear-greed-index")
async def get_fear_greed_index():
    """
    Get current Fear & Greed Index.
    """
    try:
        data = await market_service.get_fear_greed_index()
        return data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
