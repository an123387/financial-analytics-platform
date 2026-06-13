# -*- coding: utf-8 -*-
"""
AKShare data source client

AKShare provides free Chinese stock market data.
Website: https://akshare.akfamily.xyz
"""

import logging
import pandas as pd
from typing import Optional, List, Dict
import akshare as ak
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)

class AKShareClient:
    """
    AKShare API client for fetching stock data (free)
    """
    
    def __init__(self):
        """
        Initialize AKShare client
        """
        logger.info('AKShare client initialized')
    
    def is_available(self) -> bool:
        """
        Check if AKShare client is available
        """
        return True  # AKShare is always available (no authentication required)
    
    def get_stock_list(self) -> pd.DataFrame:
        """
        Get list of all A-share stocks
        
        Returns:
            DataFrame with stock information
        """
        try:
            df = ak.stock_info_a_sina()
            logger.info(f'Retrieved {len(df)} stocks from AKShare')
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
        try:
            df = ak.stock_zh_a_spot()
            
            # Filter by code
            df_filtered = df[df['代码'] == code]
            if df_filtered.empty:
                return None
            
            row = df_filtered.iloc[0]
            return {
                'code': code,
                'price': float(row.get('最新价', 0)),
                'open': float(row.get('今开', 0)),
                'high': float(row.get('最高', 0)),
                'low': float(row.get('最低', 0)),
                'volume': float(row.get('成交量', 0)),
                'change': float(row.get('涨跌', 0)),
                'change_percent': float(row.get('涨跌幅', 0).rstrip('%')) if isinstance(row.get('涨跌幅'), str) else float(row.get('涨跌幅', 0)),
            }
        except Exception as e:
            logger.error(f'Error fetching quote for {code}: {str(e)}')
            return None
    
    def get_kline_data(self, code: str, start_date: str = None, end_date: str = None, period: str = 'daily') -> pd.DataFrame:
        """
        Get K-line (candlestick) data
        
        Args:
            code: Stock code
            start_date: Start date (YYYY-MM-DD format)
            end_date: End date (YYYY-MM-DD format)
            period: Period ('daily', 'weekly', 'monthly')
        
        Returns:
            DataFrame with K-line data
        """
        try:
            if start_date is None:
                start_date = (datetime.now() - timedelta(days=365)).strftime('%Y-%m-%d')
            if end_date is None:
                end_date = datetime.now().strftime('%Y-%m-%d')
            
            df = ak.stock_zh_a_hist(symbol=code, period=period, start_date=start_date, end_date=end_date)
            logger.info(f'Retrieved {len(df)} K-line records for {code}')
            return df
        except Exception as e:
            logger.error(f'Error fetching K-line data for {code}: {str(e)}')
            return pd.DataFrame()
    
    def get_industry_info(self, code: str) -> Optional[Dict]:
        """
        Get industry and sector information
        
        Args:
            code: Stock code
        
        Returns:
            Dictionary with industry data
        """
        try:
            df = ak.stock_info_a_sina()
            df_filtered = df[df['代码'] == code]
            
            if df_filtered.empty:
                return None
            
            row = df_filtered.iloc[0]
            return {
                'code': code,
                'name': row.get('名称'),
                'industry': row.get('分类'),
            }
        except Exception as e:
            logger.error(f'Error fetching industry info for {code}: {str(e)}')
            return None
