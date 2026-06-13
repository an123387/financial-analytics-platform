# -*- coding: utf-8 -*-
"""
Stock API endpoints
"""

from flask import Blueprint, jsonify, request
from flask_cors import cross_origin
import logging
from datetime import datetime, timedelta
from modules.db.database import db
from modules.models import Stock, StockQuote, KlineData
from modules.data_fetcher import DataManager
from modules.analysis import TechnicalAnalyzer
import os

logger = logging.getLogger(__name__)
stocks_bp = Blueprint('stocks', __name__, url_prefix='/api/stocks')

data_manager = DataManager(
    tushare_token=os.getenv('TUSHARE_TOKEN'),
    enable_akshare=True
)

@stocks_bp.route('/quote/<code>', methods=['GET'])
@cross_origin()
def get_quote(code):
    """
    Get real-time quote for a stock
    
    Args:
        code: Stock code (e.g., '600000')
    
    Returns:
        JSON with real-time quote data
    """
    try:
        quote = data_manager.get_realtime_quote(code)
        
        if not quote:
            return jsonify({
                'success': False,
                'message': f'No data available for stock {code}'
            }), 404
        
        return jsonify({
            'success': True,
            'data': quote,
            'timestamp': datetime.now().isoformat()
        }), 200
    
    except Exception as e:
        logger.error(f'Error fetching quote: {str(e)}')
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500

@stocks_bp.route('/kline/<code>', methods=['GET'])
@cross_origin()
def get_kline(code):
    """
    Get K-line data for a stock
    
    Query parameters:
        - period: D (daily), W (weekly), M (monthly)
        - start_date: Start date (YYYY-MM-DD)
        - end_date: End date (YYYY-MM-DD)
        - count: Number of records (default: 100)
    """
    try:
        period = request.args.get('period', 'D')
        start_date = request.args.get('start_date')
        end_date = request.args.get('end_date')
        count = request.args.get('count', 100, type=int)
        
        df = data_manager.get_kline_data(code, start_date, end_date)
        
        if df is None or df.empty:
            return jsonify({
                'success': False,
                'message': f'No K-line data available for {code}'
            }), 404
        
        # Convert to list of dictionaries
        records = df.tail(count).to_dict('records')
        
        return jsonify({
            'success': True,
            'code': code,
            'period': period,
            'count': len(records),
            'data': records
        }), 200
    
    except Exception as e:
        logger.error(f'Error fetching K-line data: {str(e)}')
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500

@stocks_bp.route('/list', methods=['GET'])
@cross_origin()
def get_stock_list():
    """
    Get list of all stocks
    
    Query parameters:
        - market: SH, SZ, HK, US (default: SH)
        - limit: Number of results (default: 100)
    """
    try:
        market = request.args.get('market', 'SH')
        limit = request.args.get('limit', 100, type=int)
        
        stocks = Stock.query.filter_by(
            market=market,
            is_active=True
        ).limit(limit).all()
        
        return jsonify({
            'success': True,
            'count': len(stocks),
            'data': [{
                'code': s.code,
                'name': s.name,
                'market': s.market,
                'sector': s.sector,
                'industry': s.industry
            } for s in stocks]
        }), 200
    
    except Exception as e:
        logger.error(f'Error fetching stock list: {str(e)}')
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500

@stocks_bp.route('/search', methods=['GET'])
@cross_origin()
def search_stocks():
    """
    Search for stocks by code or name
    
    Query parameters:
        - q: Search query (code or name)
    """
    try:
        q = request.args.get('q', '').strip()
        
        if len(q) < 2:
            return jsonify({
                'success': False,
                'message': 'Search query must be at least 2 characters'
            }), 400
        
        stocks = Stock.query.filter(
            (Stock.code.ilike(f'%{q}%')) | (Stock.name.ilike(f'%{q}%'))
        ).limit(20).all()
        
        return jsonify({
            'success': True,
            'count': len(stocks),
            'data': [{
                'code': s.code,
                'name': s.name,
                'market': s.market
            } for s in stocks]
        }), 200
    
    except Exception as e:
        logger.error(f'Error searching stocks: {str(e)}')
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500
