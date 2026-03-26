from pydantic import BaseModel
from datetime import datetime, date
from typing import Optional

class FinancialIndicatorsBase(BaseModel):
    code: str
    report_period: date
    roe: Optional[float] = None
    gross_margin: Optional[float] = None
    asset_liability_ratio: Optional[float] = None
    accounts_receivable_turnover_days: Optional[float] = None

class FinancialIndicatorsCreate(FinancialIndicatorsBase):
    pass

class FinancialIndicatorsUpdate(BaseModel):
    roe: Optional[float] = None
    gross_margin: Optional[float] = None
    asset_liability_ratio: Optional[float] = None
    accounts_receivable_turnover_days: Optional[float] = None

class FinancialIndicators(FinancialIndicatorsBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True