# -*- coding: utf-8 -*-
"""
Backtesting engine for strategy validation
"""

import logging
import pandas as pd
import numpy as np
from typing import Dict, List, Optional
from dataclasses import dataclass
from datetime import datetime

logger = logging.getLogger(__name__)

@dataclass
class BacktestResult:
    """Container for backtest results"""
    total_trades: int
    winning_trades: int
    losing_trades: int
    win_rate: float
    total_return: float
    annual_return: float
    max_drawdown: float
    sharpe_ratio: float
    profit_factor: float

class BacktestEngine:
    """
    Simple backtesting engine for strategy validation
    """
    
    def __init__(self, initial_capital: float = 100000):
        """
        Initialize backtest engine
        
        Args:
            initial_capital: Starting capital
        """
        self.initial_capital = initial_capital
        self.trades = []
        self.equity_curve = []
    
    def backtest(self, data: pd.DataFrame, signals: pd.Series) -> BacktestResult:
        """
        Run backtest on historical data with trading signals
        
        Args:
            data: DataFrame with OHLCV data
            signals: Series with buy (1), sell (-1), hold (0) signals
        
        Returns:
            BacktestResult object
        """
        capital = self.initial_capital
        position = 0  # 0 = no position, shares = long position
        entry_price = 0
        trades = []
        equity = [capital]
        
        for i in range(len(data)):
            signal = signals.iloc[i]
            price = data['close'].iloc[i]
            
            # Buy signal
            if signal == 1 and position == 0:
                shares = int(capital / price * 0.95)  # Use 95% of capital
                position = shares
                entry_price = price
                trades.append({
                    'type': 'buy',
                    'date': data.index[i],
                    'price': price,
                    'shares': shares
                })
            
            # Sell signal
            elif signal == -1 and position > 0:
                profit = (price - entry_price) * position
                capital = capital - (entry_price * position) + (price * position)
                trades.append({
                    'type': 'sell',
                    'date': data.index[i],
                    'price': price,
                    'shares': position,
                    'profit': profit
                })
                position = 0
            
            # Update equity
            current_equity = capital + (position * price if position > 0 else 0)
            equity.append(current_equity)
        
        # Calculate metrics
        self.trades = trades
        self.equity_curve = equity
        
        return self._calculate_metrics(equity, trades)
    
    def _calculate_metrics(self, equity: List[float], trades: List[Dict]) -> BacktestResult:
        """
        Calculate performance metrics
        """
        equity = np.array(equity)
        
        # Basic metrics
        final_value = equity[-1]
        total_return = (final_value - self.initial_capital) / self.initial_capital * 100
        
        # Trade metrics
        closed_trades = [t for t in trades if t['type'] == 'sell']
        winning_trades = len([t for t in closed_trades if t.get('profit', 0) > 0])
        losing_trades = len([t for t in closed_trades if t.get('profit', 0) < 0])
        win_rate = winning_trades / len(closed_trades) * 100 if closed_trades else 0
        
        # Drawdown
        cummax = np.maximum.accumulate(equity)
        drawdown = (equity - cummax) / cummax
        max_drawdown = np.min(drawdown) * 100
        
        # Sharpe ratio (assuming 252 trading days per year)
        returns = np.diff(equity) / equity[:-1]
        annual_return = np.mean(returns) * 252 * 100
        annual_volatility = np.std(returns) * np.sqrt(252)
        sharpe_ratio = (annual_return / 100 - 0.02) / annual_volatility if annual_volatility > 0 else 0
        
        # Profit factor
        gross_profit = sum([t.get('profit', 0) for t in closed_trades if t.get('profit', 0) > 0])
        gross_loss = abs(sum([t.get('profit', 0) for t in closed_trades if t.get('profit', 0) < 0]))
        profit_factor = gross_profit / gross_loss if gross_loss > 0 else 0
        
        return BacktestResult(
            total_trades=len(closed_trades),
            winning_trades=winning_trades,
            losing_trades=losing_trades,
            win_rate=win_rate,
            total_return=total_return,
            annual_return=annual_return,
            max_drawdown=max_drawdown,
            sharpe_ratio=sharpe_ratio,
            profit_factor=profit_factor
        )
