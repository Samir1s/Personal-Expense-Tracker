"""
SQLAlchemy database models for Personal Expense Tracker.

This module defines the database schema including Transaction, Category,
Budget, RecurringRule, and Setting models with their relationships.
"""

from datetime import datetime
from decimal import Decimal
from sqlalchemy import (
    Column, Integer, String, Date, DateTime, Numeric, Text, 
    Boolean, ForeignKey, create_engine
)
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


class Transaction(Base):
    """
    Transaction model representing income or expense entries.
    
    Attributes:
        id: Primary key
        date: Transaction date
        amount: Transaction amount (positive for both income and expense)
        type: 'income' or 'expense'
        category_id: Foreign key to Category
        payment_method: Payment method used (optional)
        tags: Comma-separated tags (optional)
        note: Additional notes (optional)
        recurring_id: Foreign key to RecurringRule if auto-generated (optional)
        created_at: Timestamp when record was created
        updated_at: Timestamp when record was last updated
    """
    __tablename__ = 'transactions'
    
    id = Column(Integer, primary_key=True)
    date = Column(Date, nullable=False, index=True)
    amount = Column(Numeric(10, 2), nullable=False)
    type = Column(String(10), nullable=False, index=True)  # 'income' or 'expense'
    category_id = Column(Integer, ForeignKey('categories.id'), nullable=False, index=True)
    payment_method = Column(String(50))
    tags = Column(String(200))  # Comma-separated
    note = Column(Text)
    recurring_id = Column(Integer, ForeignKey('recurring_rules.id'))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    category = relationship('Category', back_populates='transactions')
    recurring_rule = relationship('RecurringRule', back_populates='transactions')
    
    def __repr__(self):
        return f"<Transaction(id={self.id}, date={self.date}, amount={self.amount}, type={self.type})>"


class Category(Base):
    """
    Category model for organizing transactions.
    
    Attributes:
        id: Primary key
        name: Category name (unique)
        type: 'income' or 'expense'
        created_at: Timestamp when record was created
    """
    __tablename__ = 'categories'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False, unique=True)
    type = Column(String(10), nullable=False)  # 'income' or 'expense'
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    transactions = relationship('Transaction', back_populates='category')
    budgets = relationship('Budget', back_populates='category')
    
    def __repr__(self):
        return f"<Category(id={self.id}, name={self.name}, type={self.type})>"


class Budget(Base):
    """
    Budget model for tracking spending limits.
    
    Attributes:
        id: Primary key
        category_id: Foreign key to Category
        amount: Budget limit amount
        period_start: Start date of budget period
        period_type: 'monthly' or 'yearly'
        created_at: Timestamp when record was created
        updated_at: Timestamp when record was last updated
    """
    __tablename__ = 'budgets'
    
    id = Column(Integer, primary_key=True)
    category_id = Column(Integer, ForeignKey('categories.id'), nullable=False, index=True)
    amount = Column(Numeric(10, 2), nullable=False)
    period_start = Column(Date, nullable=False, index=True)
    period_type = Column(String(20), default='monthly')  # 'monthly', 'yearly'
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    category = relationship('Category', back_populates='budgets')
    
    def __repr__(self):
        return f"<Budget(id={self.id}, category_id={self.category_id}, amount={self.amount})>"


class RecurringRule(Base):
    """
    RecurringRule model for automatic transaction generation.
    
    Attributes:
        id: Primary key
        frequency: 'daily', 'weekly', 'monthly', or 'yearly'
        next_date: Next date to generate transaction
        template_amount: Amount for generated transactions
        template_type: 'income' or 'expense'
        template_category_id: Category for generated transactions
        template_payment_method: Payment method for generated transactions (optional)
        template_tags: Tags for generated transactions (optional)
        template_note: Note for generated transactions (optional)
        is_active: Whether rule is currently active
        created_at: Timestamp when record was created
    """
    __tablename__ = 'recurring_rules'
    
    id = Column(Integer, primary_key=True)
    frequency = Column(String(20), nullable=False)  # 'daily', 'weekly', 'monthly', 'yearly'
    next_date = Column(Date, nullable=False, index=True)
    template_amount = Column(Numeric(10, 2), nullable=False)
    template_type = Column(String(10), nullable=False)
    template_category_id = Column(Integer, ForeignKey('categories.id'))
    template_payment_method = Column(String(50))
    template_tags = Column(String(200))
    template_note = Column(Text)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    transactions = relationship('Transaction', back_populates='recurring_rule')
    
    def __repr__(self):
        return f"<RecurringRule(id={self.id}, frequency={self.frequency}, next_date={self.next_date})>"


class Setting(Base):
    """
    Setting model for application configuration.
    
    Attributes:
        key: Setting key (primary key)
        value: Setting value
        updated_at: Timestamp when record was last updated
    """
    __tablename__ = 'settings'
    
    key = Column(String(100), primary_key=True)
    value = Column(Text, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<Setting(key={self.key}, value={self.value})>"
