# -*- coding: utf-8 -*-
"""
Portfolio and position models
"""

from modules.db.database import db, BaseModel
from datetime import datetime
from decimal import Decimal

class Portfolio(BaseModel):
    """
    Investment portfolio model
    """
    __tablename__ = 'portfolios'
    
    user_id = db.Column(db.Integer, nullable=False, index=True)  # Foreign key to User
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    
    is_active = db.Column(db.Boolean, default=True)
    is_default = db.Column(db.Boolean, default=False)
    
    # Relationships
    positions = db.relationship('Position', backref='portfolio', lazy='dynamic', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Portfolio {self.name}>'
    
    def get_total_value(self):
        """
        Calculate total portfolio value
        """
        return sum(pos.market_value for pos in self.positions)
    
    def get_total_cost(self):
        """
        Calculate total cost basis
        """
        return sum(pos.cost_price * pos.shares for pos in self.positions)
    
    def get_profit_loss(self):
        """
        Calculate profit/loss
        """
        return self.get_total_value() - self.get_total_cost()

class Position(BaseModel):
    """
    Individual position in portfolio
    """
    __tablename__ = 'positions'
    
    portfolio_id = db.Column(db.Integer, db.ForeignKey('portfolios.id'), nullable=False, index=True)
    stock_id = db.Column(db.Integer, db.ForeignKey('stocks.id'), nullable=False, index=True)
    code = db.Column(db.String(10), nullable=False, index=True)
    
    shares = db.Column(db.Integer, nullable=False)  # 持股数量
    cost_price = db.Column(db.Float, nullable=False)  # 成本价
    entry_date = db.Column(db.Date, nullable=False)
    
    # Current market info
    current_price = db.Column(db.Float)  # 当前价格
    market_value = db.Column(db.Float)  # 市值
    
    # Optional notes
    notes = db.Column(db.Text)
    
    def __repr__(self):
        return f'<Position {self.code}-{self.shares}sh>'
    
    def get_profit_loss(self):
        """
        Calculate position profit/loss
        """
        if self.current_price and self.cost_price:
            return (self.current_price - self.cost_price) * self.shares
        return 0
    
    def get_profit_loss_percent(self):
        """
        Calculate profit/loss percentage
        """
        if self.cost_price:
            return ((self.current_price - self.cost_price) / self.cost_price) * 100 if self.current_price else 0
        return 0
