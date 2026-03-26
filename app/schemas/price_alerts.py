from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class PriceAlertsBase(BaseModel):
    user_id: int
    code: str
    high_price_threshold: Optional[float] = None
    low_price_threshold: Optional[float] = None
    is_triggered: bool = False

class PriceAlertsCreate(PriceAlertsBase):
    pass

class PriceAlertsUpdate(BaseModel):
    high_price_threshold: Optional[float] = None
    low_price_threshold: Optional[float] = None
    is_triggered: Optional[bool] = None

class PriceAlerts(PriceAlertsBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True