import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import akshare as ak
import time
import logging
import requests

# 配置页面
st.set_page_config(
    page_title="股票资产管理系统",
    page_icon="📈",
    layout="wide"
)

# 配置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# API基础URL
API_BASE_URL = "http://localhost:8000"

# 模拟数据（当API不可用时）
def get_mock_portfolio():
    """
    获取模拟持仓数据
    """
    return pd.DataFrame({
        "code": ["600519", "000858", "601318"],
        "name": ["贵州茅台", "五粮液", "中国平安"],
        "cost_price": [1800.00, 150.00, 45.00],
        "current_price": [1850.00, 145.00, 48.00],
        "shares": [10, 100, 200],
        "cost": [18000.00, 15000.00, 9000.00],
        "value": [18500.00, 14500.00, 9600.00],
        "profit": [500.00, -500.00, 600.00],
        "profit_rate": [2.78, -3.33, 6.67]
    })

def get_mock_top_stocks():
    """
    获取模拟优质股票数据
    """
    return [
        {"code": "600519", "name": "贵州茅台", "score": 95.5},
        {"code": "000858", "name": "五粮液", "score": 92.3},
        {"code": "601318", "name": "中国平安", "score": 88.7},
        {"code": "000333", "name": "美的集团", "score": 87.5},
        {"code": "600276", "name": "恒瑞医药", "score": 86.9}
    ]

def get_mock_alerts():
    """
    获取模拟预警日志
    """
    return [
        "2026-03-25 18:00:00 - 预警触发: 600519 价格 1850.0 高于阈值 1800.0",
        "2026-03-25 17:30:00 - 预警触发: 000858 价格 145.0 低于阈值 150.0",
        "2026-03-25 17:00:00 - 预警触发: 601318 价格 48.0 高于阈值 45.0"
    ]

def get_stock_kline(code, start_date, end_date):
    """
    获取股票K线数据
    """
    try:
        stock_data = ak.stock_zh_a_hist(
            symbol=code,
            period="daily",
            start_date=start_date,
            end_date=end_date,
            adjust="qfq"
        )
        return stock_data
    except Exception as e:
        logger.error(f"获取K线数据失败: {str(e)}")
        # 返回模拟数据
        dates = pd.date_range(start=start_date, end=end_date, freq='B')
        return pd.DataFrame({
            "日期": dates,
            "开盘": [1800 + i for i in range(len(dates))],
            "收盘": [1800 + i + 5 for i in range(len(dates))],
            "最高": [1800 + i + 10 for i in range(len(dates))],
            "最低": [1800 + i - 5 for i in range(len(dates))],
            "成交量": [1000000 + i * 10000 for i in range(len(dates))]
        })

def create_kline_chart(data, stock_name):
    """
    创建K线图
    """
    fig = go.Figure(data=[go.Candlestick(
        x=data['日期'],
        open=data['开盘'],
        high=data['最高'],
        low=data['最低'],
        close=data['收盘']
    )])
    
    fig.update_layout(
        title=f"{stock_name} K线图",
        xaxis_title="日期",
        yaxis_title="价格",
        xaxis_rangeslider_visible=False,
        height=400
    )
    
    return fig

def create_radar_chart(stocks):
    """
    创建雷达图
    """
    # 模拟数据
    data = {
        "stock": [],
        "盈利性": [],
        "安全性": [],
        "增长性": []
    }
    
    for stock in stocks:
        data["stock"].append(stock["name"])
        data["盈利性"].append(80 + stock["score"] % 10)
        data["安全性"].append(75 + stock["score"] % 15)
        data["增长性"].append(70 + stock["score"] % 20)
    
    fig = px.line_polar(
        data, 
        r=[data["盈利性"], data["安全性"], data["增长性"]],
        theta=["盈利性", "安全性", "增长性"],
        color=data["stock"],
        line_close=True
    )
    
    fig.update_layout(
        title="优质股票对比",
        height=400
    )
    
    return fig

# 主页面
st.title("股票资产管理系统")

# 布局
col1, col2, col3 = st.columns([3, 3, 2])

# 左侧：我的持仓
with col1:
    st.subheader("我的持仓")
    try:
        # 尝试从API获取数据
        response = requests.get(f"{API_BASE_URL}/api/portfolio/summary/1")
        if response.status_code == 200:
            data = response.json()
            portfolio_df = pd.DataFrame(data["stocks"])
        else:
            # 使用模拟数据
            portfolio_df = get_mock_portfolio()
    except Exception as e:
        logger.error(f"获取持仓数据失败: {str(e)}")
        # 使用模拟数据
        portfolio_df = get_mock_portfolio()
    
    # 显示持仓表格
    st.dataframe(
        portfolio_df,
        hide_index=True,
        column_config={
            "code": "股票代码",
            "name": "股票名称",
            "cost_price": "成本价",
            "current_price": "当前价",
            "shares": "持股数",
            "cost": "总成本",
            "value": "总市值",
            "profit": "盈亏",
            "profit_rate": st.column_config.NumberColumn(
                "盈亏比例",
                format="%.2f%%"
            )
        }
    )
    
    # 显示总盈亏
    if "total_profit" in locals():
        st.metric("总盈亏", f"¥{data['total_profit']:.2f}")
    else:
        total_profit = portfolio_df["profit"].sum()
        st.metric("总盈亏", f"¥{total_profit:.2f}")

# 中间：优质股票推荐
with col2:
    st.subheader("优质股票推荐")
    try:
        # 尝试从API获取数据
        response = requests.get(f"{API_BASE_URL}/api/selector/top-stocks")
        if response.status_code == 200:
            top_stocks = response.json()["stocks"]
        else:
            # 使用模拟数据
            top_stocks = get_mock_top_stocks()
    except Exception as e:
        logger.error(f"获取优质股票数据失败: {str(e)}")
        # 使用模拟数据
        top_stocks = get_mock_top_stocks()
    
    # 显示优质股票列表
    top_stocks_df = pd.DataFrame(top_stocks)
    st.dataframe(
        top_stocks_df,
        hide_index=True,
        column_config={
            "code": "股票代码",
            "name": "股票名称",
            "score": st.column_config.NumberColumn(
                "综合得分",
                format="%.2f"
            )
        }
    )
    
    # 显示雷达图
    if top_stocks:
        radar_fig = create_radar_chart(top_stocks[:3])  # 只显示前3只股票
        st.plotly_chart(radar_fig)

# 右侧：实时预警监控日志
with col3:
    st.subheader("实时预警监控")
    
    # 显示预警日志
    alerts = get_mock_alerts()
    for alert in alerts:
        st.info(alert)
    
    # 刷新按钮
    if st.button("刷新日志"):
        st.rerun()

# 底部：K线图
st.subheader("股票K线图")

# 股票选择
stock_options = ["600519", "000858", "601318"]
selected_stock = st.selectbox("选择股票", stock_options)

# 日期选择
start_date = st.date_input("开始日期", value=pd.Timestamp.now() - pd.Timedelta(days=30))
end_date = st.date_input("结束日期", value=pd.Timestamp.now())

# 获取并显示K线图
if selected_stock:
    # 获取股票名称
    stock_name = {
        "600519": "贵州茅台",
        "000858": "五粮液",
        "601318": "中国平安"
    }.get(selected_stock, selected_stock)
    
    # 获取K线数据
    kline_data = get_stock_kline(
        selected_stock,
        start_date.strftime("%Y%m%d"),
        end_date.strftime("%Y%m%d")
    )
    
    # 创建并显示K线图
    kline_fig = create_kline_chart(kline_data, stock_name)
    st.plotly_chart(kline_fig, use_container_width=True)

# 自动刷新
st.text("页面每30秒自动刷新")
time.sleep(30)
st.rerun()