# -*- coding: utf-8 -*-
"""
Portfolio API endpoints
"""

from flask import Blueprint, jsonify, request
from flask_cors import cross_origin
import logging
from modules.db.database import db
from modules.models import Portfolio, Position, Stock

logger = logging.getLogger(__name__)
portfolio_bp = Blueprint('portfolio', __name__, url_prefix='/api/portfolio')

@portfolio_bp.route('/<int:portfolio_id>', methods=['GET'])
@cross_origin()
def get_portfolio(portfolio_id):
    """
    Get portfolio details
    """
    try:
        portfolio = Portfolio.query.get(portfolio_id)
        
        if not portfolio:
            return jsonify({
                'success': False,
                'message': 'Portfolio not found'
            }), 404
        
        positions = []
        total_value = 0
        total_cost = 0
        
        for pos in portfolio.positions:
            pos_data = {
                'code': pos.code,
                'shares': pos.shares,
                'cost_price': pos.cost_price,
                'current_price': pos.current_price,
                'market_value': pos.market_value,
                'profit': (pos.current_price - pos.cost_price) * pos.shares if pos.current_price else 0,
                'profit_rate': ((pos.current_price - pos.cost_price) / pos.cost_price * 100) if pos.cost_price else 0
            }
            positions.append(pos_data)
            total_value += pos.market_value or 0
            total_cost += pos.cost_price * pos.shares
        
        return jsonify({
            'success': True,
            'data': {
                'id': portfolio.id,
                'name': portfolio.name,
                'description': portfolio.description,
                'total_value': total_value,
                'total_cost': total_cost,
                'profit': total_value - total_cost,
                'profit_rate': (total_value - total_cost) / total_cost * 100 if total_cost > 0 else 0,
                'positions': positions
            }
        }), 200
    
    except Exception as e:
        logger.error(f'Error fetching portfolio: {str(e)}')
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500

@portfolio_bp.route('', methods=['POST'])
@cross_origin()
def create_portfolio():
    """
    Create new portfolio
    """
    try:
        data = request.get_json()
        
        portfolio = Portfolio(
            user_id=data.get('user_id', 1),  # Default user
            name=data.get('name'),
            description=data.get('description')
        )
        
        db.session.add(portfolio)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Portfolio created successfully',
            'data': {'id': portfolio.id}
        }), 201
    
    except Exception as e:
        db.session.rollback()
        logger.error(f'Error creating portfolio: {str(e)}')
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500

@portfolio_bp.route('/<int:portfolio_id>/position', methods=['POST'])
@cross_origin()
def add_position(portfolio_id):
    """
    Add position to portfolio
    """
    try:
        data = request.get_json()
        portfolio = Portfolio.query.get(portfolio_id)
        
        if not portfolio:
            return jsonify({
                'success': False,
                'message': 'Portfolio not found'
            }), 404
        
        position = Position(
            portfolio_id=portfolio_id,
            code=data.get('code'),
            shares=data.get('shares'),
            cost_price=data.get('cost_price'),
            entry_date=data.get('entry_date'),
            current_price=data.get('current_price')
        )
        
        # Get stock
        stock = Stock.query.filter_by(code=data.get('code')).first()
        if stock:
            position.stock_id = stock.id
        
        db.session.add(position)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Position added successfully',
            'data': {'position_id': position.id}
        }), 201
    
    except Exception as e:
        db.session.rollback()
        logger.error(f'Error adding position: {str(e)}')
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500
