# -*- coding: utf-8 -*-
"""
Configuration management for Flask application
"""

import os
from datetime import timedelta

class Config:
    """
    Base configuration
    """
    # Flask
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    JSON_SORT_KEYS = False
    JSONIFY_PRETTYPRINT_REGULAR = False
    
    # SQLAlchemy
    SQLALCHEMY_DATABASE_URI = os.getenv(
        'DATABASE_URL',
        'sqlite:///financial_platform.db'
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ECHO = False
    
    # Redis
    REDIS_URL = os.getenv('REDIS_URL', 'redis://localhost:6379/0')
    CACHE_EXPIRE = int(os.getenv('CACHE_EXPIRE', 3600))  # 1 hour
    
    # Data Sources
    TUSHARE_TOKEN = os.getenv('TUSHARE_TOKEN', '')
    AKSHARE_ENABLED = os.getenv('AKSHARE_ENABLED', 'true').lower() == 'true'
    
    # Scheduler
    SCHEDULER_ENABLED = True
    STOCK_UPDATE_INTERVAL = int(os.getenv('STOCK_UPDATE_INTERVAL', 300))  # 5 minutes
    
    # Logging
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_FILE = os.getenv('LOG_FILE', 'logs/app.log')
    
    # API
    API_TITLE = 'Financial Analytics Platform API'
    API_VERSION = 'v1'
    API_DESCRIPTION = 'Professional stock analysis and portfolio management API'
    
    # CORS
    CORS_ORIGINS = os.getenv('CORS_ORIGINS', '*')
    
    # Rate Limiting
    RATELIMIT_ENABLED = True
    RATELIMIT_STORAGE_URL = 'redis://localhost:6379/1'

class DevelopmentConfig(Config):
    """
    Development environment configuration
    """
    DEBUG = True
    TESTING = False
    SQLALCHEMY_ECHO = True
    SQLALCHEMY_DATABASE_URI = os.getenv(
        'DATABASE_URL',
        'sqlite:///financial_platform_dev.db'
    )

class TestingConfig(Config):
    """
    Testing environment configuration
    """
    DEBUG = True
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    SCHEDULER_ENABLED = False
    RATELIMIT_ENABLED = False

class ProductionConfig(Config):
    """
    Production environment configuration
    """
    DEBUG = False
    TESTING = False
    SQLALCHEMY_ECHO = False

# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
