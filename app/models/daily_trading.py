from sqlalchemy import Column, Integer, String, Date, DECIMAL, BIGINT, TIMESTAMP, UniqueConstraint
from sqlalchemy import types
TINYINT = types.SmallInteger
from sqlalchemy.sql import func
from app.database import Base

class DailyTrading(Base):
    __tablename__ = "daily_trading"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    code = Column(String(10), nullable=False, comment="股票代码")
    trading_date = Column(Date, nullable=False, comment="交易日期")
    open_price = Column(DECIMAL(10, 2), comment="开盘价")
    close_price = Column(DECIMAL(10, 2), comment="收盘价")
    high_price = Column(DECIMAL(10, 2), comment="最高价")
    low_price = Column(DECIMAL(10, 2), comment="最低价")
    volume = Column(BIGINT, comment="成交量")
    amount = Column(DECIMAL(20, 2), comment="成交额")
    turnover_rate = Column(DECIMAL(10, 4), comment="换手率")
    is_limit_up = Column(TINYINT, default=0, comment="是否涨停")
    created_at = Column(TIMESTAMP, server_default=func.current_timestamp())
    updated_at = Column(TIMESTAMP, server_default=func.current_timestamp(), onupdate=func.current_timestamp())
    
    __table_args__ = (
        UniqueConstraint('code', 'trading_date', name='uk_code_date'),
    )