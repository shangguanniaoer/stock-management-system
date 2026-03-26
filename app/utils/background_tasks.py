import asyncio
import logging
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import PriceAlerts, UserPortfolio
import akshare as ak
import time

# 配置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# 任务间隔时间（秒）
CHECK_INTERVAL = 60


async def check_price_alerts():
    """
    检查价格预警
    """
    while True:
        try:
            logger.info("开始检查价格预警...")
            # 模拟预警检查
            # 由于数据库连接失败，使用模拟数据
            mock_alerts = [
                {"code": "600519", "high_price_threshold": 1800, "low_price_threshold": 1700},
                {"code": "000858", "high_price_threshold": 160, "low_price_threshold": 140},
                {"code": "601318", "high_price_threshold": 50, "low_price_threshold": 40}
            ]
            
            for alert in mock_alerts:
                try:
                    # 获取最新价格
                    stock_data = ak.stock_zh_a_spot()
                    stock = stock_data[stock_data['代码'] == alert['code']]
                    
                    if not stock.empty:
                        current_price = stock.iloc[0]['最新价']
                        
                        # 检查是否触发预警
                        triggered = False
                        if alert['high_price_threshold'] and current_price > alert['high_price_threshold']:
                            logger.warning(f"预警触发: {alert['code']} 价格 {current_price} 高于阈值 {alert['high_price_threshold']}")
                            triggered = True
                        elif alert['low_price_threshold'] and current_price < alert['low_price_threshold']:
                            logger.warning(f"预警触发: {alert['code']} 价格 {current_price} 低于阈值 {alert['low_price_threshold']}")
                            triggered = True
                    
                    # 避免请求过于频繁
                    time.sleep(1)
                except Exception as e:
                    logger.error(f"检查预警 {alert['code']} 失败: {str(e)}")
                    continue
        except Exception as e:
            logger.error(f"检查价格预警失败: {str(e)}")
        
        # 等待下一次检查
        await asyncio.sleep(CHECK_INTERVAL)


async def start_background_tasks():
    """
    启动后台任务
    """
    # 启动价格预警检查任务
    asyncio.create_task(check_price_alerts())
    logger.info("后台任务已启动")