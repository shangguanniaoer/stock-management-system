from sqlalchemy import Column, Integer, String, Date, DECIMAL, TIMESTAMP, UniqueConstraint
from sqlalchemy.sql import func
from app.database import Base

class FinancialIndicators(Base):
    __tablename__ = "financial_indicators"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    code = Column(String(10), nullable=False, comment="股票代码")
    report_period = Column(Date, nullable=False, comment="报告期")
    roe = Column(DECIMAL(10, 4), comment="净资产收益率(ROE)")
    gross_margin = Column(DECIMAL(10, 4), comment="销售毛利率")
    asset_liability_ratio = Column(DECIMAL(10, 4), comment="资产负债率")
    accounts_receivable_turnover_days = Column(DECIMAL(10, 2), comment="应收账款周转天数")
    created_at = Column(TIMESTAMP, server_default=func.current_timestamp())
    updated_at = Column(TIMESTAMP, server_default=func.current_timestamp(), onupdate=func.current_timestamp())
    
    __table_args__ = (
        UniqueConstraint('code', 'report_period', name='uk_code_period'),
    )