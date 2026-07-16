"""API v1 router configuration"""
from fastapi import APIRouter
from app.api.v1.endpoints import auth, users, market, portfolio, watchlist, trades, alerts, subscriptions, payments

api_router = APIRouter()

# Authentication endpoints
api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])

# User endpoints
api_router.include_router(users.router, prefix="/users", tags=["Users"])

# Market data endpoints
api_router.include_router(market.router, prefix="/market", tags=["Market Data"])

# Portfolio endpoints
api_router.include_router(portfolio.router, prefix="/portfolio", tags=["Portfolio"])

# Watchlist endpoints
api_router.include_router(watchlist.router, prefix="/watchlist", tags=["Watchlist"])

# Trading endpoints
api_router.include_router(trades.router, prefix="/trades", tags=["Paper Trading"])

# Alert endpoints
api_router.include_router(alerts.router, prefix="/alerts", tags=["Alerts"])

# Subscription endpoints
api_router.include_router(subscriptions.router, prefix="/subscriptions", tags=["Subscriptions"])

# Payment endpoints
api_router.include_router(payments.router, prefix="/payments", tags=["Payments"])
