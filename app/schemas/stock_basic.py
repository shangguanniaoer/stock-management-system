from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class StockBasicBase(BaseModel):
    code: str
    name: str
    industry: Optional[str] = None

class StockBasicCreate(StockBasicBase):
    pass

class StockBasicUpdate(BaseModel):
    name: Optional[str] = None
    industry: Optional[str] = None

class StockBasic(StockBasicBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True