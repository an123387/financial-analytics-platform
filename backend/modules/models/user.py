# -*- coding: utf-8 -*-
"""
User model for authentication and profile management
"""

from modules.db.database import db, BaseModel
from datetime import datetime
import bcrypt

class User(BaseModel):
    """
    User account model
    """
    __tablename__ = 'users'
    
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    
    first_name = db.Column(db.String(100))
    last_name = db.Column(db.String(100))
    
    is_active = db.Column(db.Boolean, default=True)
    is_verified = db.Column(db.Boolean, default=False)
    
    # Preferences
    preferred_language = db.Column(db.String(10), default='zh_CN')
    timezone = db.Column(db.String(50), default='Asia/Shanghai')
    
    last_login = db.Column(db.DateTime)
    
    def __repr__(self):
        return f'<User {self.username}>'
    
    def set_password(self, password):
        """
        Hash and set password
        """
        self.password_hash = bcrypt.hashpw(
            password.encode('utf-8'),
            bcrypt.gensalt(rounds=12)
        ).decode('utf-8')
    
    def check_password(self, password):
        """
        Verify password
        """
        return bcrypt.checkpw(
            password.encode('utf-8'),
            self.password_hash.encode('utf-8')
        )
