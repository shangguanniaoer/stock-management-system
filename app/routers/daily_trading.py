from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from datetime import date
from app.database import get_db
from app.models import DailyTrading
from app.schemas import DailyTrading as DailyTradingSchema, DailyTradingCreate, DailyTradingUpdate

router = APIRouter(prefix="/api/daily-trading", tags=["daily-trading"])

@router.get("", response_model=List[DailyTradingSchema])
async def get_daily_trading(
    code: str = Query(None, description="股票代码"),
    start_date: date = Query(None, description="开始日期"),
    end_date: date = Query(None, description="结束日期"),
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    query = db.query(DailyTrading)
    if code:
        query = query.filter(DailyTrading.code == code)
    if start_date:
        query = query.filter(DailyTrading.trading_date >= start_date)
    if end_date:
        query = query.filter(DailyTrading.trading_date <= end_date)
    trading_data = query.offset(skip).limit(limit).all()
    return trading_data

@router.get("/{code}/{date}", response_model=DailyTradingSchema)
async def get_daily_trading_by_date(code: str, date: date, db: Session = Depends(get_db)):
    trading_data = db.query(DailyTrading).filter(
        DailyTrading.code == code,
        DailyTrading.trading_date == date
    ).first()
    if trading_data is None:
        raise HTTPException(status_code=404, detail="Trading data not found")
    return trading_data

@router.post("", response_model=DailyTradingSchema)
async def create_daily_trading(trading: DailyTradingCreate, db: Session = Depends(get_db)):
    db_trading = db.query(DailyTrading).filter(
        DailyTrading.code == trading.code,
        DailyTrading.trading_date == trading.trading_date
    ).first()
    if db_trading:
        raise HTTPException(status_code=400, detail="Trading data already exists for this date")
    db_trading = DailyTrading(**trading.model_dump())
    db.add(db_trading)
    db.commit()
    db.refresh(db_trading)
    return db_trading

@router.put("/{code}/{date}", response_model=DailyTradingSchema)
async def update_daily_trading(code: str, date: date, trading: DailyTradingUpdate, db: Session = Depends(get_db)):
    db_trading = db.query(DailyTrading).filter(
        DailyTrading.code == code,
        DailyTrading.trading_date == date
    ).first()
    if db_trading is None:
        raise HTTPException(status_code=404, detail="Trading data not found")
    for key, value in trading.model_dump(exclude_unset=True).items():
        setattr(db_trading, key, value)
    db.commit()
    db.refresh(db_trading)
    return db_trading

@router.delete("/{code}/{date}")
async def delete_daily_trading(code: str, date: date, db: Session = Depends(get_db)):
    db_trading = db.query(DailyTrading).filter(
        DailyTrading.code == code,
        DailyTrading.trading_date == date
    ).first()
    if db_trading is None:
        raise HTTPException(status_code=404, detail="Trading data not found")
    db.delete(db_trading)
    db.commit()
    return {"message": "Trading data deleted successfully"}