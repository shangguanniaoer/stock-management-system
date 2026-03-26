from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from datetime import date
from app.database import get_db
from app.models import FinancialIndicators
from app.schemas import FinancialIndicators as FinancialIndicatorsSchema, FinancialIndicatorsCreate, FinancialIndicatorsUpdate

router = APIRouter(prefix="/api/financial-indicators", tags=["financial-indicators"])

@router.get("", response_model=List[FinancialIndicatorsSchema])
async def get_financial_indicators(
    code: str = Query(None, description="股票代码"),
    start_period: date = Query(None, description="开始报告期"),
    end_period: date = Query(None, description="结束报告期"),
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    query = db.query(FinancialIndicators)
    if code:
        query = query.filter(FinancialIndicators.code == code)
    if start_period:
        query = query.filter(FinancialIndicators.report_period >= start_period)
    if end_period:
        query = query.filter(FinancialIndicators.report_period <= end_period)
    indicators = query.offset(skip).limit(limit).all()
    return indicators

@router.get("/{code}/{period}", response_model=FinancialIndicatorsSchema)
async def get_financial_indicators_by_period(code: str, period: date, db: Session = Depends(get_db)):
    indicators = db.query(FinancialIndicators).filter(
        FinancialIndicators.code == code,
        FinancialIndicators.report_period == period
    ).first()
    if indicators is None:
        raise HTTPException(status_code=404, detail="Financial indicators not found")
    return indicators

@router.post("", response_model=FinancialIndicatorsSchema)
async def create_financial_indicators(indicators: FinancialIndicatorsCreate, db: Session = Depends(get_db)):
    db_indicators = db.query(FinancialIndicators).filter(
        FinancialIndicators.code == indicators.code,
        FinancialIndicators.report_period == indicators.report_period
    ).first()
    if db_indicators:
        raise HTTPException(status_code=400, detail="Financial indicators already exist for this period")
    db_indicators = FinancialIndicators(**indicators.model_dump())
    db.add(db_indicators)
    db.commit()
    db.refresh(db_indicators)
    return db_indicators

@router.put("/{code}/{period}", response_model=FinancialIndicatorsSchema)
async def update_financial_indicators(code: str, period: date, indicators: FinancialIndicatorsUpdate, db: Session = Depends(get_db)):
    db_indicators = db.query(FinancialIndicators).filter(
        FinancialIndicators.code == code,
        FinancialIndicators.report_period == period
    ).first()
    if db_indicators is None:
        raise HTTPException(status_code=404, detail="Financial indicators not found")
    for key, value in indicators.model_dump(exclude_unset=True).items():
        setattr(db_indicators, key, value)
    db.commit()
    db.refresh(db_indicators)
    return db_indicators

@router.delete("/{code}/{period}")
async def delete_financial_indicators(code: str, period: date, db: Session = Depends(get_db)):
    db_indicators = db.query(FinancialIndicators).filter(
        FinancialIndicators.code == code,
        FinancialIndicators.report_period == period
    ).first()
    if db_indicators is None:
        raise HTTPException(status_code=404, detail="Financial indicators not found")
    db.delete(db_indicators)
    db.commit()
    return {"message": "Financial indicators deleted successfully"}