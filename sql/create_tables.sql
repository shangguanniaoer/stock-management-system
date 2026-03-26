-- 创建数据库（如果不存在）
CREATE DATABASE IF NOT EXISTS stock_management CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE stock_management;

-- 股票基本信息表
CREATE TABLE IF NOT EXISTS stock_basic (
    id INT AUTO_INCREMENT PRIMARY KEY,
    code VARCHAR(10) NOT NULL UNIQUE COMMENT '股票代码',
    name VARCHAR(50) NOT NULL COMMENT '股票名称',
    industry VARCHAR(50) COMMENT '行业',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='股票基本信息表';

-- 日度交易数据表
CREATE TABLE IF NOT EXISTS daily_trading (
    id INT AUTO_INCREMENT PRIMARY KEY,
    code VARCHAR(10) NOT NULL COMMENT '股票代码',
    trading_date DATE NOT NULL COMMENT '交易日期',
    open_price DECIMAL(10,2) COMMENT '开盘价',
    close_price DECIMAL(10,2) COMMENT '收盘价',
    high_price DECIMAL(10,2) COMMENT '最高价',
    low_price DECIMAL(10,2) COMMENT '最低价',
    volume BIGINT COMMENT '成交量',
    amount DECIMAL(20,2) COMMENT '成交额',
    turnover_rate DECIMAL(10,4) COMMENT '换手率',
    is_limit_up TINYINT(1) DEFAULT 0 COMMENT '是否涨停',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE KEY uk_code_date (code, trading_date)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='日度交易数据表';

-- 财务指标表
CREATE TABLE IF NOT EXISTS financial_indicators (
    id INT AUTO_INCREMENT PRIMARY KEY,
    code VARCHAR(10) NOT NULL COMMENT '股票代码',
    report_period DATE NOT NULL COMMENT '报告期',
    roe DECIMAL(10,4) COMMENT '净资产收益率(ROE)',
    gross_margin DECIMAL(10,4) COMMENT '销售毛利率',
    asset_liability_ratio DECIMAL(10,4) COMMENT '资产负债率',
    accounts_receivable_turnover_days DECIMAL(10,2) COMMENT '应收账款周转天数',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE KEY uk_code_period (code, report_period)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='财务指标表';

-- 用户持仓表
CREATE TABLE IF NOT EXISTS user_portfolio (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL COMMENT '用户ID',
    code VARCHAR(10) NOT NULL COMMENT '股票代码',
    cost_price DECIMAL(10,2) NOT NULL COMMENT '成本价',
    shares INT NOT NULL COMMENT '持股数',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE KEY uk_user_code (user_id, code)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户持仓表';

-- 价格预警表
CREATE TABLE IF NOT EXISTS price_alerts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL COMMENT '用户ID',
    code VARCHAR(10) NOT NULL COMMENT '股票代码',
    high_price_threshold DECIMAL(10,2) COMMENT '最高价阈值',
    low_price_threshold DECIMAL(10,2) COMMENT '最低价阈值',
    is_triggered TINYINT(1) DEFAULT 0 COMMENT '是否已触发',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE KEY uk_user_code (user_id, code)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='价格预警表';