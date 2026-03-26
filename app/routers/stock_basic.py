from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models import StockBasic
from app.schemas import StockBasic as StockBasicSchema, StockBasicCreate, StockBasicUpdate

router = APIRouter(prefix="/api/stocks", tags=["stocks"])

@router.get("", response_model=List[StockBasicSchema])
async def get_stocks(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    stocks = db.query(StockBasic).offset(skip).limit(limit).all()
    return stocks

@router.get("/{stock_code}", response_model=StockBasicSchema)
async def get_stock(stock_code: str, db: Session = Depends(get_db)):
    stock = db.query(StockBasic).filter(StockBasic.code == stock_code).first()
    if stock is None:
        raise HTTPException(status_code=404, detail="Stock not found")
    return stock

@router.post("", response_model=StockBasicSchema)
async def create_stock(stock: StockBasicCreate, db: Session = Depends(get_db)):
    db_stock = db.query(StockBasic).filter(StockBasic.code == stock.code).first()
    if db_stock:
        raise HTTPException(status_code=400, detail="Stock code already exists")
    db_stock = StockBasic(**stock.model_dump())
    db.add(db_stock)
    db.commit()
    db.refresh(db_stock)
    return db_stock

@router.put("/{stock_code}", response_model=StockBasicSchema)
async def update_stock(stock_code: str, stock: StockBasicUpdate, db: Session = Depends(get_db)):
    db_stock = db.query(StockBasic).filter(StockBasic.code == stock_code).first()
    if db_stock is None:
        raise HTTPException(status_code=404, detail="Stock not found")
    for key, value in stock.model_dump(exclude_unset=True).items():
        setattr(db_stock, key, value)
    db.commit()
    db.refresh(db_stock)
    return db_stock

@router.delete("/{stock_code}")
async def delete_stock(stock_code: str, db: Session = Depends(get_db)):
    db_stock = db.query(StockBasic).filter(StockBasic.code == stock_code).first()
    if db_stock is None:
        raise HTTPException(status_code=404, detail="Stock not found")
    db.delete(db_stock)
    db.commit()
    return {"message": "Stock deleted successfully"}