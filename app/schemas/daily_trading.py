from pydantic import BaseModel
from datetime import datetime, date
from typing import Optional

class DailyTradingBase(BaseModel):
    code: str
    trading_date: date
    open_price: Optional[float] = None
    close_price: Optional[float] = None
    high_price: Optional[float] = None
    low_price: Optional[float] = None
    volume: Optional[int] = None
    amount: Optional[float] = None
    turnover_rate: Optional[float] = None
    is_limit_up: bool = False

class DailyTradingCreate(DailyTradingBase):
    pass

class DailyTradingUpdate(BaseModel):
    open_price: Optional[float] = None
    close_price: Optional[float] = None
    high_price: Optional[float] = None
    low_price: Optional[float] = None
    volume: Optional[int] = None
    amount: Optional[float] = None
    turnover_rate: Optional[float] = None
    is_limit_up: Optional[bool] = None

class DailyTrading(DailyTradingBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True