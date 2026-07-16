"""Watchlist management endpoints"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.models.watchlist import Watchlist, WatchlistItem
from app.models.user import User
from app.schemas import WatchlistResponse, CreateWatchlistRequest, AddWatchlistItemRequest

router = APIRouter()

@router.get("/", response_model=list[WatchlistResponse])
async def get_watchlists(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(None)
):
    """
    Get all user watchlists.
    """
    stmt = select(Watchlist).where(Watchlist.user_id == current_user.id)
    result = await db.execute(stmt)
    watchlists = result.scalars().all()
    
    return watchlists

@router.post("/", response_model=WatchlistResponse, status_code=201)
async def create_watchlist(
    request: CreateWatchlistRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(None)
):
    """
    Create a new watchlist.
    """
    watchlist = Watchlist(
        user_id=current_user.id,
        name=request.name,
        description=request.description
    )
    
    db.add(watchlist)
    await db.commit()
    await db.refresh(watchlist)
    
    return watchlist

@router.delete("/{watchlist_id}")
async def delete_watchlist(
    watchlist_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(None)
):
    """
    Delete a watchlist.
    """
    stmt = select(Watchlist).where(
        Watchlist.id == watchlist_id,
        Watchlist.user_id == current_user.id
    )
    result = await db.execute(stmt)
    watchlist = result.scalars().first()
    
    if not watchlist:
        raise HTTPException(status_code=404, detail="Watchlist not found")
    
    await db.delete(watchlist)
    await db.commit()
    
    return {"message": "Watchlist deleted"}

@router.get("/{watchlist_id}/items")
async def get_watchlist_items(
    watchlist_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(None)
):
    """
    Get all items in a watchlist.
    """
    stmt = select(WatchlistItem).join(Watchlist).where(
        Watchlist.id == watchlist_id,
        Watchlist.user_id == current_user.id
    )
    result = await db.execute(stmt)
    items = result.scalars().all()
    
    return items

@router.post("/{watchlist_id}/items")
async def add_watchlist_item(
    watchlist_id: int,
    request: AddWatchlistItemRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(None)
):
    """
    Add an item to a watchlist.
    """
    # Verify watchlist ownership
    stmt = select(Watchlist).where(
        Watchlist.id == watchlist_id,
        Watchlist.user_id == current_user.id
    )
    result = await db.execute(stmt)
    watchlist = result.scalars().first()
    
    if not watchlist:
        raise HTTPException(status_code=404, detail="Watchlist not found")
    
    item = WatchlistItem(
        watchlist_id=watchlist_id,
        symbol=request.symbol,
        asset_type=request.asset_type,
        name=request.name,
        notes=request.notes
    )
    
    db.add(item)
    await db.commit()
    await db.refresh(item)
    
    return item

@router.delete("/{watchlist_id}/items/{item_id}")
async def remove_watchlist_item(
    watchlist_id: int,
    item_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(None)
):
    """
    Remove an item from a watchlist.
    """
    stmt = select(WatchlistItem).join(Watchlist).where(
        WatchlistItem.id == item_id,
        Watchlist.id == watchlist_id,
        Watchlist.user_id == current_user.id
    )
    result = await db.execute(stmt)
    item = result.scalars().first()
    
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    
    await db.delete(item)
    await db.commit()
    
    return {"message": "Item removed from watchlist"}
