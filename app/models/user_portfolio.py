from sqlalchemy import Column, Integer, String, DECIMAL, TIMESTAMP, UniqueConstraint
from sqlalchemy.sql import func
from app.database import Base

class UserPortfolio(Base):
    __tablename__ = "user_portfolio"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, nullable=False, comment="用户ID")
    code = Column(String(10), nullable=False, comment="股票代码")
    cost_price = Column(DECIMAL(10, 2), nullable=False, comment="成本价")
    shares = Column(Integer, nullable=False, comment="持股数")
    created_at = Column(TIMESTAMP, server_default=func.current_timestamp())
    updated_at = Column(TIMESTAMP, server_default=func.current_timestamp(), onupdate=func.current_timestamp())
    
    __table_args__ = (
        UniqueConstraint('user_id', 'code', name='uk_user_code'),
    )