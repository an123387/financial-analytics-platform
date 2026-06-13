# -*- coding: utf-8 -*-
"""
Stock-related data models
"""

from modules.db.database import db, BaseModel
from datetime import datetime

class Stock(BaseModel):
    """
    Stock information model
    """
    __tablename__ = 'stocks'
    
    code = db.Column(db.String(10), unique=True, nullable=False, index=True)
    name = db.Column(db.String(100), nullable=False)
    market = db.Column(db.String(10), nullable=False)  # 'SH', 'SZ', 'HK', 'US'
    sector = db.Column(db.String(50))
    industry = db.Column(db.String(50))
    is_active = db.Column(db.Boolean, default=True)
    
    # Relationships
    quotes = db.relationship('StockQuote', backref='stock', lazy='dynamic', cascade='all, delete-orphan')
    klines = db.relationship('KlineData', backref='stock', lazy='dynamic', cascade='all, delete-orphan')
    positions = db.relationship('Position', backref='stock', lazy='dynamic')
    
    def __repr__(self):
        return f'<Stock {self.code}-{self.name}>'

class StockQuote(BaseModel):
    """
    Real-time stock quotes
    """
    __tablename__ = 'stock_quotes'
    
    stock_id = db.Column(db.Integer, db.ForeignKey('stocks.id'), nullable=False, index=True)
    code = db.Column(db.String(10), nullable=False, index=True)
    
    price = db.Column(db.Float, nullable=False)
    change = db.Column(db.Float)  # 涨跌
    change_percent = db.Column(db.Float)  # 涨跌幅 %
    
    open = db.Column(db.Float)
    high = db.Column(db.Float)
    low = db.Column(db.Float)
    close = db.Column(db.Float)
    
    volume = db.Column(db.BigInteger)  # 成交量
    amount = db.Column(db.BigInteger)  # 成交额
    
    pe_ratio = db.Column(db.Float)  # 市盈率
    pb_ratio = db.Column(db.Float)  # 市净率
    
    timestamp = db.Column(db.DateTime, nullable=False, index=True)
    
    def __repr__(self):
        return f'<Quote {self.code}@{self.price}>'

class KlineData(BaseModel):
    """
    K-line (candlestick) data for stocks
    """
    __tablename__ = 'kline_data'
    
    stock_id = db.Column(db.Integer, db.ForeignKey('stocks.id'), nullable=False, index=True)
    code = db.Column(db.String(10), nullable=False, index=True)
    
    period = db.Column(db.String(10), nullable=False)  # '1m', '5m', 'D', 'W', 'M'
    
    trade_date = db.Column(db.Date, nullable=False, index=True)
    open = db.Column(db.Float, nullable=False)
    high = db.Column(db.Float, nullable=False)
    low = db.Column(db.Float, nullable=False)
    close = db.Column(db.Float, nullable=False)
    
    volume = db.Column(db.BigInteger)  # 成交量
    amount = db.Column(db.BigInteger)  # 成交额
    
    # Additional technical data
    ma5 = db.Column(db.Float)  # 5-day moving average
    ma10 = db.Column(db.Float)
    ma20 = db.Column(db.Float)
    
    __table_args__ = (
        db.Index('idx_code_period_date', 'code', 'period', 'trade_date'),
    )
    
    def __repr__(self):
        return f'<Kline {self.code}-{self.period}-{self.trade_date}>'
