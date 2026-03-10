"""
AQuant Core Engine
A股量化交易核心引擎
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Callable
from dataclasses import dataclass
from enum import Enum
import logging
from loguru import logger


class OrderType(Enum):
    MARKET = "market"
    LIMIT = "limit"
    STOP = "stop"


class OrderSide(Enum):
    BUY = "buy"
    SELL = "sell"


@dataclass
class Order:
    symbol: str
    side: OrderSide
    quantity: float
    order_type: OrderType = OrderType.MARKET
    price: Optional[float] = None
    timestamp: datetime = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()


@dataclass
class Position:
    symbol: str
    quantity: float
    avg_cost: float
    current_price: float = 0.0
    
    @property
    def market_value(self) -> float:
        return self.quantity * self.current_price
    
    @property
    def unrealized_pnl(self) -> float:
        return (self.current_price - self.avg_cost) * self.quantity


@dataclass
class Portfolio:
    cash: float
    positions: Dict[str, Position]
    
    @property
    def total_value(self) -> float:
        return self.cash + sum(p.market_value for p in self.positions.values())
    
    @property
    def total_pnl(self) -> float:
        return sum(p.unrealized_pnl for p in self.positions.values())


class AQuantEngine:
    """AQuant核心引擎"""
    
    def __init__(self, initial_capital: float = 1000000.0):
        self.initial_capital = initial_capital
        self.portfolio = Portfolio(
            cash=initial_capital,
            positions={}
        )
        self.orders: List[Order] = []
        self.trades: List[Dict] = []
        self.strategies: List = []
        self.data_cache: Dict[str, pd.DataFrame] = {}
        
        logger.info(f"AQuant Engine initialized with capital: {initial_capital}")
    
    def add_strategy(self, strategy):
        """添加策略"""
        self.strategies.append(strategy)
        strategy.engine = self
        logger.info(f"Strategy added: {strategy.name}")
    
    def get_data(self, symbol: str, start: str, end: str) -> pd.DataFrame:
        """获取数据（带缓存）"""
        cache_key = f"{symbol}_{start}_{end}"
        if cache_key not in self.data_cache:
            # 这里会调用数据模块
            pass
        return self.data_cache.get(cache_key, pd.DataFrame())
    
    def place_order(self, order: Order) -> bool:
        """下单"""
        self.orders.append(order)
        
        if order.side == OrderSide.BUY:
            cost = order.quantity * (order.price or 0)
            if cost > self.portfolio.cash:
                logger.warning(f"Insufficient cash for order: {order}")
                return False
            self.portfolio.cash -= cost
        
        logger.info(f"Order placed: {order}")
        return True
    
    def update_positions(self, prices: Dict[str, float]):
        """更新持仓价格"""
        for symbol, price in prices.items():
            if symbol in self.portfolio.positions:
                self.portfolio.positions[symbol].current_price = price
    
    def get_metrics(self) -> Dict:
        """获取绩效指标"""
        total_return = (self.portfolio.total_value - self.initial_capital) / self.initial_capital
        
        return {
            "total_value": self.portfolio.total_value,
            "cash": self.portfolio.cash,
            "total_pnl": self.portfolio.total_pnl,
            "total_return": total_return,
            "positions_count": len(self.portfolio.positions),
            "orders_count": len(self.orders)
        }
    
    def run(self):
        """运行引擎"""
        logger.info("AQuant Engine started")
        for strategy in self.strategies:
            strategy.on_start()
        
    def stop(self):
        """停止引擎"""
        logger.info("AQuant Engine stopped")
        for strategy in self.strategies:
            strategy.on_stop()
