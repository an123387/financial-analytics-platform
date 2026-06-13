# -*- coding: utf-8 -*-
"""
API routes initialization
"""

from .stocks import stocks_bp
from .portfolio import portfolio_bp
from .analysis import analysis_bp
from .alerts import alerts_bp
from .backtest import backtest_bp

def create_api_blueprints():
    """
    Create and return all API blueprints
    """
    return [
        stocks_bp,
        portfolio_bp,
        analysis_bp,
        alerts_bp,
        backtest_bp
    ]
