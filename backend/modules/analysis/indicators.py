# -*- coding: utf-8 -*-
"""
Technical analysis module with 20+ indicators
"""

import logging
import numpy as np
import pandas as pd
import talib
from typing import Dict, List, Optional
from dataclasses import dataclass
from datetime import datetime

logger = logging.getLogger(__name__)

@dataclass
class IndicatorResult:
    """Container for indicator calculation results"""
    name: str
    values: List[float]
    timestamp: datetime = None

class TechnicalAnalyzer:
    """
    Comprehensive technical analysis calculator using TA-Lib
    """
    
    def __init__(self, data: pd.DataFrame = None):
        """
        Initialize analyzer with price data
        
        Args:
            data: DataFrame with OHLCV data
        """
        self.data = data
        self.results = {}
    
    # Moving Averages
    def calculate_ma(self, close: np.ndarray, period: int = 20) -> np.ndarray:
        """Simple Moving Average"""
        try:
            return talib.SMA(close, timeperiod=period)
        except Exception as e:
            logger.error(f'Error calculating MA{period}: {str(e)}')
            return np.array([])
    
    def calculate_ema(self, close: np.ndarray, period: int = 20) -> np.ndarray:
        """Exponential Moving Average"""
        try:
            return talib.EMA(close, timeperiod=period)
        except Exception as e:
            logger.error(f'Error calculating EMA{period}: {str(e)}')
            return np.array([])
    
    def calculate_wma(self, close: np.ndarray, period: int = 20) -> np.ndarray:
        """Weighted Moving Average"""
        try:
            return talib.WMA(close, timeperiod=period)
        except Exception as e:
            logger.error(f'Error calculating WMA{period}: {str(e)}')
            return np.array([])
    
    # Momentum Indicators
    def calculate_macd(self, close: np.ndarray) -> Dict[str, np.ndarray]:
        """
        MACD (Moving Average Convergence Divergence)
        
        Returns:
            Dictionary with 'dif', 'dea', 'hist' arrays
        """
        try:
            dif, dea, hist = talib.MACD(close, fastperiod=12, slowperiod=26, signalperiod=9)
            return {'dif': dif, 'dea': dea, 'hist': hist}
        except Exception as e:
            logger.error(f'Error calculating MACD: {str(e)}')
            return {'dif': np.array([]), 'dea': np.array([]), 'hist': np.array([])}
    
    def calculate_rsi(self, close: np.ndarray, period: int = 14) -> np.ndarray:
        """
        Relative Strength Index (RSI)
        
        Values: 0-100
        - Below 30: Oversold
        - Above 70: Overbought
        """
        try:
            return talib.RSI(close, timeperiod=period)
        except Exception as e:
            logger.error(f'Error calculating RSI: {str(e)}')
            return np.array([])
    
    def calculate_stoch(self, high: np.ndarray, low: np.ndarray, close: np.ndarray) -> Dict[str, np.ndarray]:
        """
        Stochastic Oscillator (KDJ)
        
        Returns:
            Dictionary with 'k', 'd', 'j' arrays
        """
        try:
            k, d = talib.STOCH(high, low, close, fastk_period=9, slowk_period=3, slowd_period=3)
            j = 3 * k - 2 * d  # J = 3K - 2D
            return {'k': k, 'd': d, 'j': j}
        except Exception as e:
            logger.error(f'Error calculating Stochastic: {str(e)}')
            return {'k': np.array([]), 'd': np.array([]), 'j': np.array([])}
    
    # Volatility Indicators
    def calculate_bollinger_bands(self, close: np.ndarray, period: int = 20) -> Dict[str, np.ndarray]:
        """
        Bollinger Bands
        
        Returns:
            Dictionary with 'upper', 'middle', 'lower' arrays
        """
        try:
            upper, middle, lower = talib.BBANDS(close, timeperiod=period, nbdevup=2, nbdevdn=2)
            return {'upper': upper, 'middle': middle, 'lower': lower}
        except Exception as e:
            logger.error(f'Error calculating Bollinger Bands: {str(e)}')
            return {'upper': np.array([]), 'middle': np.array([]), 'lower': np.array([])}
    
    def calculate_atr(self, high: np.ndarray, low: np.ndarray, close: np.ndarray, period: int = 14) -> np.ndarray:
        """
        Average True Range (volatility indicator)
        """
        try:
            return talib.ATR(high, low, close, timeperiod=period)
        except Exception as e:
            logger.error(f'Error calculating ATR: {str(e)}')
            return np.array([])
    
    # Volume Indicators
    def calculate_obv(self, close: np.ndarray, volume: np.ndarray) -> np.ndarray:
        """
        On-Balance Volume
        """
        try:
            return talib.OBV(close, volume)
        except Exception as e:
            logger.error(f'Error calculating OBV: {str(e)}')
            return np.array([])
    
    def calculate_ad(self, high: np.ndarray, low: np.ndarray, close: np.ndarray, volume: np.ndarray) -> np.ndarray:
        """
        Accumulation/Distribution
        """
        try:
            return talib.AD(high, low, close, volume)
        except Exception as e:
            logger.error(f'Error calculating A/D: {str(e)}')
            return np.array([])
    
    # Trend Indicators
    def calculate_adx(self, high: np.ndarray, low: np.ndarray, close: np.ndarray, period: int = 14) -> np.ndarray:
        """
        Average Directional Index (trend strength)
        
        Values: 0-100
        - Below 20: Weak trend
        - Above 40: Strong trend
        """
        try:
            return talib.ADX(high, low, close, timeperiod=period)
        except Exception as e:
            logger.error(f'Error calculating ADX: {str(e)}')
            return np.array([])
    
    def calculate_aroon(self, high: np.ndarray, low: np.ndarray, period: int = 25) -> Dict[str, np.ndarray]:
        """
        Aroon Oscillator
        """
        try:
            aroon_down, aroon_up = talib.AROON(high, low, timeperiod=period)
            aroon_osc = aroon_up - aroon_down
            return {'up': aroon_up, 'down': aroon_down, 'osc': aroon_osc}
        except Exception as e:
            logger.error(f'Error calculating Aroon: {str(e)}')
            return {'up': np.array([]), 'down': np.array([]), 'osc': np.array([])}
    
    # Pattern Recognition
    def detect_support_resistance(self, close: np.ndarray, window: int = 20) -> Dict[str, float]:
        """
        Detect support and resistance levels
        """
        try:
            support = np.min(close[-window:])
            resistance = np.max(close[-window:])
            current = close[-1]
            
            return {
                'support': float(support),
                'resistance': float(resistance),
                'current': float(current),
                'distance_to_support': float((current - support) / support * 100),
                'distance_to_resistance': float((resistance - current) / resistance * 100)
            }
        except Exception as e:
            logger.error(f'Error detecting support/resistance: {str(e)}')
            return {}
    
    # Composite Analysis
    def analyze_all(self, data: pd.DataFrame) -> Dict:
        """
        Perform comprehensive technical analysis
        
        Args:
            data: DataFrame with columns ['open', 'high', 'low', 'close', 'volume']
        
        Returns:
            Dictionary with all indicator results
        """
        if data.empty:
            logger.warning('Empty data for analysis')
            return {}
        
        self.data = data
        close = data['close'].values
        high = data['high'].values
        low = data['low'].values
        volume = data['volume'].values
        
        results = {}
        
        # Moving Averages
        results['ma5'] = self.calculate_ma(close, 5)[-1] if len(self.calculate_ma(close, 5)) > 0 else None
        results['ma10'] = self.calculate_ma(close, 10)[-1] if len(self.calculate_ma(close, 10)) > 0 else None
        results['ma20'] = self.calculate_ma(close, 20)[-1] if len(self.calculate_ma(close, 20)) > 0 else None
        results['ma50'] = self.calculate_ma(close, 50)[-1] if len(self.calculate_ma(close, 50)) > 0 else None
        results['ma200'] = self.calculate_ma(close, 200)[-1] if len(self.calculate_ma(close, 200)) > 0 else None
        
        # MACD
        macd_results = self.calculate_macd(close)
        results['macd_dif'] = float(macd_results['dif'][-1]) if len(macd_results['dif']) > 0 else None
        results['macd_dea'] = float(macd_results['dea'][-1]) if len(macd_results['dea']) > 0 else None
        results['macd_hist'] = float(macd_results['hist'][-1]) if len(macd_results['hist']) > 0 else None
        
        # RSI
        rsi_val = self.calculate_rsi(close)
        results['rsi'] = float(rsi_val[-1]) if len(rsi_val) > 0 else None
        
        # Stochastic
        stoch_results = self.calculate_stoch(high, low, close)
        results['k'] = float(stoch_results['k'][-1]) if len(stoch_results['k']) > 0 else None
        results['d'] = float(stoch_results['d'][-1]) if len(stoch_results['d']) > 0 else None
        results['j'] = float(stoch_results['j'][-1]) if len(stoch_results['j']) > 0 else None
        
        # Bollinger Bands
        bb_results = self.calculate_bollinger_bands(close)
        results['bb_upper'] = float(bb_results['upper'][-1]) if len(bb_results['upper']) > 0 else None
        results['bb_middle'] = float(bb_results['middle'][-1]) if len(bb_results['middle']) > 0 else None
        results['bb_lower'] = float(bb_results['lower'][-1]) if len(bb_results['lower']) > 0 else None
        
        # ATR
        atr_val = self.calculate_atr(high, low, close)
        results['atr'] = float(atr_val[-1]) if len(atr_val) > 0 else None
        
        # ADX
        adx_val = self.calculate_adx(high, low, close)
        results['adx'] = float(adx_val[-1]) if len(adx_val) > 0 else None
        
        # Support & Resistance
        results['support_resistance'] = self.detect_support_resistance(close)
        
        return results
