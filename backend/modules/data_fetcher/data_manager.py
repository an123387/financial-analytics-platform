# -*- coding: utf-8 -*-
"""
Data manager for coordinating multiple data sources
"""

import logging
from typing import Optional, Dict, List
from .tushare_client import TushareClient
from .akshare_client import AKShareClient

logger = logging.getLogger(__name__)

class DataManager:
    """
    Manages data fetching from multiple sources with fallback strategy
    """
    
    def __init__(self, tushare_token: Optional[str] = None, enable_akshare: bool = True):
        """
        Initialize data manager
        
        Args:
            tushare_token: Tushare API token
            enable_akshare: Whether to enable AKShare (free)
        """
        self.tushare = TushareClient(tushare_token)
        self.akshare = AKShareClient() if enable_akshare else None
        logger.info('DataManager initialized')
    
    def get_realtime_quote(self, code: str) -> Optional[Dict]:
        """
        Get real-time quote with fallback strategy
        
        Args:
            code: Stock code
        
        Returns:
            Quote data from available source
        """
        # Try Tushare first (higher quality data)
        if self.tushare.is_available():
            quote = self.tushare.get_realtime_quote(code)
            if quote:
                return quote
        
        # Fallback to AKShare
        if self.akshare and self.akshare.is_available():
            quote = self.akshare.get_realtime_quote(code)
            if quote:
                return quote
        
        logger.warning(f'No data source available for {code}')
        return None
    
    def get_kline_data(self, code: str, start_date: str = None, end_date: str = None):
        """
        Get K-line data with fallback strategy
        
        Args:
            code: Stock code
            start_date: Start date
            end_date: End date
        
        Returns:
            K-line data from available source
        """
        # Try Tushare first
        if self.tushare.is_available():
            df = self.tushare.get_kline_data(code, start_date, end_date)
            if not df.empty:
                return df
        
        # Fallback to AKShare
        if self.akshare and self.akshare.is_available():
            df = self.akshare.get_kline_data(code, start_date, end_date)
            if not df.empty:
                return df
        
        logger.warning(f'No K-line data available for {code}')
        return None
