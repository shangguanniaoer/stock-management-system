from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models import UserPortfolio
from app.schemas import UserPortfolio as UserPortfolioSchema, UserPortfolioCreate, UserPortfolioUpdate
import akshare as ak

router = APIRouter(prefix="/api/portfolio", tags=["portfolio"])

@router.get("", response_model=List[UserPortfolioSchema])
async def get_user_portfolio(
    user_id: int = Query(..., description="用户ID"),
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    portfolio = db.query(UserPortfolio).filter(UserPortfolio.user_id == user_id).offset(skip).limit(limit).all()
    return portfolio

@router.get("/{user_id}/{code}", response_model=UserPortfolioSchema)
async def get_user_stock(user_id: int, code: str, db: Session = Depends(get_db)):
    portfolio = db.query(UserPortfolio).filter(
        UserPortfolio.user_id == user_id,
        UserPortfolio.code == code
    ).first()
    if portfolio is None:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    return portfolio

@router.post("", response_model=UserPortfolioSchema)
async def create_user_portfolio(portfolio: UserPortfolioCreate, db: Session = Depends(get_db)):
    db_portfolio = db.query(UserPortfolio).filter(
        UserPortfolio.user_id == portfolio.user_id,
        UserPortfolio.code == portfolio.code
    ).first()
    if db_portfolio:
        raise HTTPException(status_code=400, detail="Stock already in portfolio")
    db_portfolio = UserPortfolio(**portfolio.model_dump())
    db.add(db_portfolio)
    db.commit()
    db.refresh(db_portfolio)
    return db_portfolio

@router.put("/{user_id}/{code}", response_model=UserPortfolioSchema)
async def update_user_portfolio(user_id: int, code: str, portfolio: UserPortfolioUpdate, db: Session = Depends(get_db)):
    db_portfolio = db.query(UserPortfolio).filter(
        UserPortfolio.user_id == user_id,
        UserPortfolio.code == code
    ).first()
    if db_portfolio is None:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    for key, value in portfolio.model_dump(exclude_unset=True).items():
        setattr(db_portfolio, key, value)
    db.commit()
    db.refresh(db_portfolio)
    return db_portfolio

@router.delete("/{user_id}/{code}")
async def delete_user_portfolio(user_id: int, code: str, db: Session = Depends(get_db)):
    db_portfolio = db.query(UserPortfolio).filter(
        UserPortfolio.user_id == user_id,
        UserPortfolio.code == code
    ).first()
    if db_portfolio is None:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    db.delete(db_portfolio)
    db.commit()
    return {"message": "Portfolio deleted successfully"}

@router.get("/summary/{user_id}")
async def get_portfolio_summary(user_id: int, db: Session = Depends(get_db)):
    """
    获取用户持仓盈亏总结
    """
    try:
        # 获取用户持仓
        portfolio = db.query(UserPortfolio).filter(UserPortfolio.user_id == user_id).all()
        if not portfolio:
            return {"total_value": 0, "total_profit": 0, "profit_rate": 0, "stocks": []}
        
        # 获取最新股票价格
        stock_data = ak.stock_zh_a_spot()
        stock_price_map = {row['代码']: row['最新价'] for _, row in stock_data.iterrows()}
        
        total_cost = 0
        total_value = 0
        stocks = []
        
        for item in portfolio:
            current_price = stock_price_map.get(item.code, 0)
            cost = item.cost_price * item.shares
            value = current_price * item.shares
            profit = value - cost
            profit_rate = (profit / cost) * 100 if cost > 0 else 0
            
            total_cost += cost
            total_value += value
            
            stocks.append({
                "code": item.code,
                "cost_price": float(item.cost_price),
                "current_price": current_price,
                "shares": item.shares,
                "cost": round(cost, 2),
                "value": round(value, 2),
                "profit": round(profit, 2),
                "profit_rate": round(profit_rate, 2)
            })
        
        total_profit = total_value - total_cost
        profit_rate = (total_profit / total_cost) * 100 if total_cost > 0 else 0
        
        return {
            "total_cost": round(total_cost, 2),
            "total_value": round(total_value, 2),
            "total_profit": round(total_profit, 2),
            "profit_rate": round(profit_rate, 2),
            "stocks": stocks
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取持仓总结失败: {str(e)}")