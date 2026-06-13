# -*- coding: utf-8 -*-
"""
Technical analysis API endpoints
"""

from flask import Blueprint, jsonify, request
from flask_cors import cross_origin
import logging
import pandas as pd
from modules.data_fetcher import DataManager
from modules.analysis import TechnicalAnalyzer, SignalGenerator
import os

logger = logging.getLogger(__name__)
analysis_bp = Blueprint('analysis', __name__, url_prefix='/api/analysis')

data_manager = DataManager(
    tushare_token=os.getenv('TUSHARE_TOKEN'),
    enable_akshare=True
)

@analysis_bp.route('/indicators/<code>', methods=['GET'])
@cross_origin()
def calculate_indicators(code):
    """
    Calculate technical indicators for a stock
    
    Query parameters:
        - period: D (daily), W (weekly), M (monthly)
        - count: Number of candles (default: 100)
    """
    try:
        period = request.args.get('period', 'D')
        count = request.args.get('count', 100, type=int)
        
        # Get K-line data
        df = data_manager.get_kline_data(code)
        
        if df is None or df.empty:
            return jsonify({
                'success': False,
                'message': f'No data available for {code}'
            }), 404
        
        # Ensure required columns
        required_cols = ['open', 'high', 'low', 'close', 'volume']
        for col in required_cols:
            if col not in df.columns:
                df[col] = 0
        
        # Calculate indicators
        analyzer = TechnicalAnalyzer()
        indicators = analyzer.analyze_all(df.tail(count))
        
        return jsonify({
            'success': True,
            'code': code,
            'indicators': indicators
        }), 200
    
    except Exception as e:
        logger.error(f'Error calculating indicators: {str(e)}')
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500

@analysis_bp.route('/signals/<code>', methods=['GET'])
@cross_origin()
def generate_signals(code):
    """
    Generate trading signals for a stock
    """
    try:
        # Get K-line data
        df = data_manager.get_kline_data(code)
        
        if df is None or df.empty:
            return jsonify({
                'success': False,
                'message': f'No data available for {code}'
            }), 404
        
        # Calculate indicators
        analyzer = TechnicalAnalyzer()
        indicators = analyzer.analyze_all(df.tail(100))
        
        # Generate signals
        signals = SignalGenerator.generate_signals(indicators)
        
        return jsonify({
            'success': True,
            'code': code,
            'signals': signals
        }), 200
    
    except Exception as e:
        logger.error(f'Error generating signals: {str(e)}')
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500
