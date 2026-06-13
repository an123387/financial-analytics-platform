#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Financial Analytics Platform - Main Application Entry Point

A professional-grade stock analytics and portfolio management platform.
"""

import os
import logging
from datetime import datetime
from flask import Flask, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from config import config
from modules.db.database import db
from modules.api import create_api_blueprints
from modules.scheduler import init_scheduler

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

migrate = Migrate()

def create_app(config_name='development'):
    """
    Application factory function
    
    Args:
        config_name: Configuration environment (development, testing, production)
    
    Returns:
        Flask application instance
    """
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(config[config_name])
    
    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    CORS(app, resources={r"/api/*": {"origins": "*"}})
    
    # Register error handlers
    @app.errorhandler(400)
    def bad_request(error):
        return jsonify({
            'success': False,
            'message': 'Bad Request',
            'error': str(error)
        }), 400
    
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            'success': False,
            'message': 'Resource not found',
            'error': str(error)
        }), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        logger.error(f'Internal server error: {str(error)}')
        return jsonify({
            'success': False,
            'message': 'Internal server error',
            'error': 'An unexpected error occurred'
        }), 500
    
    # Health check endpoint
    @app.route('/health')
    def health():
        return jsonify({
            'status': 'healthy',
            'timestamp': datetime.utcnow().isoformat(),
            'version': '1.0.0'
        }), 200
    
    # API version endpoint
    @app.route('/api/version')
    def version():
        return jsonify({
            'version': '1.0.0',
            'api_version': 'v1',
            'timestamp': datetime.utcnow().isoformat()
        }), 200
    
    # Register API blueprints
    api_blueprints = create_api_blueprints()
    for blueprint in api_blueprints:
        app.register_blueprint(blueprint)
    
    # Create database tables
    with app.app_context():
        db.create_all()
        logger.info('Database initialized')
        
        # Initialize background scheduler
        if config_name != 'testing':
            init_scheduler(app)
    
    logger.info(f'Application initialized in {config_name} mode')
    return app

if __name__ == '__main__':
    config_name = os.getenv('FLASK_ENV', 'development')
    app = create_app(config_name)
    
    debug = config_name == 'development'
    port = int(os.getenv('FLASK_PORT', 5000))
    
    logger.info(f'Starting server on port {port}')
    app.run(host='0.0.0.0', port=port, debug=debug)
