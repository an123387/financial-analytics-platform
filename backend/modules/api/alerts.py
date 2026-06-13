# -*- coding: utf-8 -*-
"""
Alert management API endpoints
"""

from flask import Blueprint, jsonify, request
from flask_cors import cross_origin
import logging
from datetime import datetime
from modules.db.database import db
from modules.models import Alert

logger = logging.getLogger(__name__)
alerts_bp = Blueprint('alerts', __name__, url_prefix='/api/alerts')

@alerts_bp.route('', methods=['GET'])
@cross_origin()
def get_alerts():
    """
    Get user's alerts
    """
    try:
        user_id = request.args.get('user_id', 1, type=int)
        enabled_only = request.args.get('enabled_only', True, type=bool)
        
        query = Alert.query.filter_by(user_id=user_id)
        
        if enabled_only:
            query = query.filter_by(is_enabled=True)
        
        alerts = query.all()
        
        return jsonify({
            'success': True,
            'count': len(alerts),
            'data': [{
                'id': a.id,
                'code': a.stock_code,
                'name': a.stock_name,
                'type': a.alert_type,
                'condition': a.condition,
                'target': a.target_value,
                'enabled': a.is_enabled,
                'triggered': a.is_triggered
            } for a in alerts]
        }), 200
    
    except Exception as e:
        logger.error(f'Error fetching alerts: {str(e)}')
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500

@alerts_bp.route('', methods=['POST'])
@cross_origin()
def create_alert():
    """
    Create new alert
    """
    try:
        data = request.get_json()
        
        alert = Alert(
            user_id=data.get('user_id', 1),
            stock_code=data.get('code'),
            stock_name=data.get('name'),
            alert_type=data.get('type', 'price'),
            condition=data.get('condition'),
            target_value=data.get('target'),
            is_enabled=data.get('enabled', True),
            notify_email=data.get('notify_email', False),
            notify_sms=data.get('notify_sms', False)
        )
        
        db.session.add(alert)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Alert created successfully',
            'data': {'id': alert.id}
        }), 201
    
    except Exception as e:
        db.session.rollback()
        logger.error(f'Error creating alert: {str(e)}')
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500

@alerts_bp.route('/<int:alert_id>', methods=['DELETE'])
@cross_origin()
def delete_alert(alert_id):
    """
    Delete alert
    """
    try:
        alert = Alert.query.get(alert_id)
        
        if not alert:
            return jsonify({
                'success': False,
                'message': 'Alert not found'
            }), 404
        
        db.session.delete(alert)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Alert deleted successfully'
        }), 200
    
    except Exception as e:
        db.session.rollback()
        logger.error(f'Error deleting alert: {str(e)}')
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500
