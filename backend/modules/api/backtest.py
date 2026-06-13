# -*- coding: utf-8 -*-
"""
Backtest API endpoints
"""

from flask import Blueprint, jsonify, request
from flask_cors import cross_origin
import logging
import pandas as pd
from modules.data_fetcher import DataManager
from modules.analysis import TechnicalAnalyzer, SignalGenerator, BacktestEngine
import os

logger = logging.getLogger(__name__)
backtest_bp = Blueprint('backtest', __name__, url_prefix='/api/backtest')

data_manager = DataManager(
    tushare_token=os.getenv('TUSHARE_TOKEN'),
    enable_akshare=True
)

@backtest_bp.route('/run', methods=['POST'])
@cross_origin()
def run_backtest():
    """
    Run backtest on a strategy
    
    Request body:
        {
            "code": "600000",
            "start_date": "2023-01-01",
            "end_date": "2024-01-01",
            "initial_capital": 100000
        }
    """
    try:
        data = request.get_json()
        code = data.get('code')
        start_date = data.get('start_date')
        end_date = data.get('end_date')
        initial_capital = data.get('initial_capital', 100000)
        
        # Get K-line data
        df = data_manager.get_kline_data(code, start_date, end_date)
        
        if df is None or df.empty:
            return jsonify({
                'success': False,
                'message': f'No data available for {code}'
            }), 404
        
        # Ensure required columns and convert to numeric
        required_cols = ['open', 'high', 'low', 'close', 'volume']
        for col in required_cols:
            if col not in df.columns:
                df[col] = 0
            df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)
        
        # Generate signals for each row
        analyzer = TechnicalAnalyzer()
        signals = []
        
        for i in range(len(df)):
            window = df.iloc[max(0, i-99):i+1]
            if len(window) < 20:
                signals.append(0)  # Hold
                continue
            
            indicators = analyzer.analyze_all(window)
            signal_data = SignalGenerator.generate_signals(indicators)
            
            if signal_data['overall']['signal'] == 'buy':
                signals.append(1)
            elif signal_data['overall']['signal'] == 'sell':
                signals.append(-1)
            else:
                signals.append(0)
        
        # Run backtest
        engine = BacktestEngine(initial_capital)
        df.index = range(len(df))
        result = engine.backtest(df, pd.Series(signals))
        
        return jsonify({
            'success': True,
            'code': code,
            'result': {
                'total_trades': result.total_trades,
                'winning_trades': result.winning_trades,
                'losing_trades': result.losing_trades,
                'win_rate': f'{result.win_rate:.2f}%',
                'total_return': f'{result.total_return:.2f}%',
                'annual_return': f'{result.annual_return:.2f}%',
                'max_drawdown': f'{result.max_drawdown:.2f}%',
                'sharpe_ratio': f'{result.sharpe_ratio:.2f}',
                'profit_factor': f'{result.profit_factor:.2f}'
            }
        }), 200
    
    except Exception as e:
        logger.error(f'Error running backtest: {str(e)}')
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500
