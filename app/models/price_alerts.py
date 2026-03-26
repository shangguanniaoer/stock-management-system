from sqlalchemy import Column, Integer, String, DECIMAL, TIMESTAMP, UniqueConstraint
from sqlalchemy import types
TINYINT = types.SmallInteger
from sqlalchemy.sql import func
from app.database import Base

class PriceAlerts(Base):
    __tablename__ = "price_alerts"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, nullable=False, comment="用户ID")
    code = Column(String(10), nullable=False, comment="股票代码")
    high_price_threshold = Column(DECIMAL(10, 2), comment="最高价阈值")
    low_price_threshold = Column(DECIMAL(10, 2), comment="最低价阈值")
    is_triggered = Column(TINYINT, default=0, comment="是否已触发")
    created_at = Column(TIMESTAMP, server_default=func.current_timestamp())
    updated_at = Column(TIMESTAMP, server_default=func.current_timestamp(), onupdate=func.current_timestamp())
    
    __table_args__ = (
        UniqueConstraint('user_id', 'code', name='uk_user_code'),
    )