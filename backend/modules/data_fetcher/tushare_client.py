# -*- coding: utf-8 -*-
"""
Tushare data source client

Tushare provides comprehensive Chinese stock market data.
Website: https://tushare.pro
"""

import os
import logging
import pandas as pd
from typing import Optional, List, Dict
import tushare as ts
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)

class TushareClient:
    """
    Tushare API client for fetching stock data
    """
    
    def __init__(self, token: Optional[str] = None):
        """
        Initialize Tushare client
        
        Args:
            token: Tushare API token (from https://tushare.pro)
        """
        self.token = token or os.getenv('TUSHARE_TOKEN')
        if not self.token:
            logger.warning('Tushare token not provided')
            self.pro = None
        else:
            ts.set_token(self.token)
            self.pro = ts.pro_api()
            logger.info('Tushare client initialized')
    
    def is_available(self) -> bool:
        """
        Check if Tushare client is available
        """
        return self.pro is not None and self.token
    
    def get_stock_list(self) -> pd.DataFrame:
        """
        Get list of all A-share stocks
        
        Returns:
            DataFrame with stock information
        """
        if not self.is_available():
            logger.error('Tushare not available')
            return pd.DataFrame()
        
        try:
            df = self.pro.stock_basic(exchange='', list_status='L')
            logger.info(f'Retrieved {len(df)} stocks from Tushare')
            return df
        except Exception as e:
            logger.error(f'Error fetching stock list: {str(e)}')
            return pd.DataFrame()
    
    def get_realtime_quote(self, code: str) -> Optional[Dict]:
        """
        Get real-time quote for a stock
        
        Args:
            code: Stock code (e.g., '600000')
        
        Returns:
            Dictionary with quote data
        """
        if not self.is_available():
            return None
        
        try:
            ts_code = f'{code}.SH' if code.startswith('6') else f'{code}.SZ'
            df = self.pro.daily(ts_code=ts_code, start_date=datetime.now().strftime('%Y%m%d'))
            
            if df.empty:
                return None
            
            row = df.iloc[0]
            return {
                'code': code,
                'price': row.get('close'),
                'open': row.get('open'),
                'high': row.get('high'),
                'low': row.get('low'),
                'volume': row.get('vol'),
                'amount': row.get('amount'),
                'change': row.get('close') - row.get('open') if row.get('close') and row.get('open') else None,
                'change_percent': ((row.get('close') - row.get('open')) / row.get('open') * 100) if row.get('close') and row.get('open') else None,
            }
        except Exception as e:
            logger.error(f'Error fetching quote for {code}: {str(e)}')
            return None
    
    def get_kline_data(self, code: str, start_date: str = None, end_date: str = None, freq: str = 'D') -> pd.DataFrame:
        """
        Get K-line (candlestick) data
        
        Args:
            code: Stock code
            start_date: Start date (YYYYMMDD format)
            end_date: End date (YYYYMMDD format)
            freq: Frequency ('D', 'W', 'M')
        
        Returns:
            DataFrame with K-line data
        """
        if not self.is_available():
            return pd.DataFrame()
        
        try:
            if start_date is None:
                start_date = (datetime.now() - timedelta(days=365)).strftime('%Y%m%d')
            if end_date is None:
                end_date = datetime.now().strftime('%Y%m%d')
            
            ts_code = f'{code}.SH' if code.startswith('6') else f'{code}.SZ'
            df = self.pro.daily(ts_code=ts_code, start_date=start_date, end_date=end_date)
            
            logger.info(f'Retrieved {len(df)} K-line records for {code}')
            return df
        except Exception as e:
            logger.error(f'Error fetching K-line data for {code}: {str(e)}')
            return pd.DataFrame()
    
    def get_financial_data(self, code: str) -> Optional[Dict]:
        """
        Get financial indicators
        
        Args:
            code: Stock code
        
        Returns:
            Dictionary with financial data
        """
        if not self.is_available():
            return None
        
        try:
            ts_code = f'{code}.SH' if code.startswith('6') else f'{code}.SZ'
            df = self.pro.daily_basic(ts_code=ts_code, fields='ts_code,trade_date,pe,pb')
            
            if df.empty:
                return None
            
            row = df.iloc[0]
            return {
                'code': code,
                'pe_ratio': row.get('pe'),
                'pb_ratio': row.get('pb'),
            }
        except Exception as e:
            logger.error(f'Error fetching financial data for {code}: {str(e)}')
            return None
