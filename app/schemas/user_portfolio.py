from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class UserPortfolioBase(BaseModel):
    user_id: int
    code: str
    cost_price: float
    shares: int

class UserPortfolioCreate(UserPortfolioBase):
    pass

class UserPortfolioUpdate(BaseModel):
    cost_price: Optional[float] = None
    shares: Optional[int] = None

class UserPortfolio(UserPortfolioBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True