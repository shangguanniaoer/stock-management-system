from fastapi import APIRouter, HTTPException
from app.utils.stock_selector import StockSelector

router = APIRouter(prefix="/api/selector", tags=["selector"])

@router.get("/top-stocks")
async def get_top_stocks(top_n: int = 10):
    """
    获取优质股Top N列表
    """
    try:
        selector = StockSelector()
        top_stocks = selector.select_top_stocks(top_n)
        return {
            "total": len(top_stocks),
            "stocks": top_stocks
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取优质股列表失败: {str(e)}")