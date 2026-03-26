from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import stock_basic_router, daily_trading_router, financial_indicators_router, user_portfolio_router, price_alerts_router, stock_selector_router
from app.utils.background_tasks import start_background_tasks

app = FastAPI(
    title="股票资产管理系统",
    description="提供股票数据管理和用户资产跟踪功能",
    version="1.0.0"
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 启动后台任务
@app.on_event("startup")
async def startup_event():
    await start_background_tasks()

# 注册路由
app.include_router(stock_basic_router)
app.include_router(daily_trading_router)
app.include_router(financial_indicators_router)
app.include_router(user_portfolio_router)
app.include_router(price_alerts_router)
app.include_router(stock_selector_router)

@app.get("/")
async def root():
    return {"message": "股票资产管理系统API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}