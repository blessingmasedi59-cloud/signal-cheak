"""API v1 router - Main entry point for all API routes"""
from fastapi import APIRouter
from app.api.v1.endpoints import auth, users, market, portfolio, watchlist, trades, alerts, subscriptions, payments

api_router = APIRouter()

# Include routers
api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
api_router.include_router(users.router, prefix="/users", tags=["Users"])
api_router.include_router(market.router, prefix="/market", tags=["Market Data"])
api_router.include_router(portfolio.router, prefix="/portfolio", tags=["Portfolio"])
api_router.include_router(watchlist.router, prefix="/watchlist", tags=["Watchlist"])
api_router.include_router(trades.router, prefix="/trades", tags=["Paper Trading"])
api_router.include_router(alerts.router, prefix="/alerts", tags=["Alerts"])
api_router.include_router(subscriptions.router, prefix="/subscriptions", tags=["Subscriptions"])
api_router.include_router(payments.router, prefix="/payments", tags=["Payments"])

__all__ = ["api_router"]
