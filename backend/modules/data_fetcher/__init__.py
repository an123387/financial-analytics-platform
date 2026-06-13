# -*- coding: utf-8 -*-
"""
Data fetcher module for retrieving stock data from various sources
"""

from .tushare_client import TushareClient
from .akshare_client import AKShareClient
from .data_manager import DataManager

__all__ = ['TushareClient', 'AKShareClient', 'DataManager']
