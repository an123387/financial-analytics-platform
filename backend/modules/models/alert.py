# -*- coding: utf-8 -*-
"""
Alert and notification models
"""

from modules.db.database import db, BaseModel
from datetime import datetime
from enum import Enum

class AlertType(Enum):
    PRICE = 'price'          # 价格预警
    INDICATOR = 'indicator'  # 技术指标预警
    TECHNICAL = 'technical'  # 技术面预警
    FUND = 'fund'            # 资金面预警

class Alert(BaseModel):
    """
    Price and technical alerts
    """
    __tablename__ = 'alerts'
    
    user_id = db.Column(db.Integer, nullable=False, index=True)
    stock_code = db.Column(db.String(10), nullable=False, index=True)
    stock_name = db.Column(db.String(100))
    
    alert_type = db.Column(db.String(20), nullable=False)  # price, indicator, technical, fund
    
    # Condition details
    condition = db.Column(db.String(50), nullable=False)  # above, below, cross, etc.
    target_value = db.Column(db.Float)  # Target price or value
    indicator_name = db.Column(db.String(50))  # For technical alerts
    
    # Status
    is_enabled = db.Column(db.Boolean, default=True)
    is_triggered = db.Column(db.Boolean, default=False)
    trigger_time = db.Column(db.DateTime)
    
    # Notification method
    notify_email = db.Column(db.Boolean, default=False)
    notify_sms = db.Column(db.Boolean, default=False)
    notify_weixin = db.Column(db.Boolean, default=False)
    
    notes = db.Column(db.Text)
    
    def __repr__(self):
        return f'<Alert {self.stock_code}-{self.alert_type}>'
