"""
Repository layer for database operations.

Provides CRUD operations and queries for all models.
"""

from typing import List, Optional, Dict, Any
from datetime import date
from sqlalchemy import and_, or_, desc, asc
from db.models import Transaction, Category, Budget, RecurringRule, Setting


class TransactionRepository:
    """Repository for Transaction operations."""
    
    def __init__(self, session):
        self.session = session
    
    def create(self, transaction: Transaction) -> Transaction:
        """Create a new transaction."""
        self.session.add(transaction)
        self.session.commit()
        self.session.refresh(transaction)
        return transaction
    
    def get(self, transaction_id: int) -> Optional[Transaction]:
        """Get transaction by ID."""
        return self.session.query(Transaction).filter_by(id=transaction_id).first()
    
    def get_all(self, filters: Optional[Dict[str, Any]] = None, 
                sort_by: str = 'date', order: str = 'desc',
                limit: Optional[int] = None, offset: Optional[int] = None) -> List[Transaction]:
        """
        Get all transactions with optional filtering and sorting.
        
        Args:
            filters: Dictionary of filter criteria
            sort_by: Column to sort by
            order: 'asc' or 'desc'
            limit: Maximum number of results
            offset: Number of results to skip
        """
        query = self.session.query(Transaction)
        
        # Apply filters
        if filters:
            if 'start_date' in filters and 'end_date' in filters:
                query = query.filter(
                    and_(
                        Transaction.date >= filters['start_date'],
                        Transaction.date <= filters['end_date']
                    )
                )
            if 'category_ids' in filters and filters['category_ids']:
                query = query.filter(Transaction.category_id.in_(filters['category_ids']))
            if 'type' in filters:
                query = query.filter(Transaction.type == filters['type'])
            if 'min_amount' in filters:
                query = query.filter(Transaction.amount >= filters['min_amount'])
            if 'max_amount' in filters:
                query = query.filter(Transaction.amount <= filters['max_amount'])
            if 'tags' in filters and filters['tags']:
                # Search for any of the tags
                tag_conditions = [Transaction.tags.like(f'%{tag}%') for tag in filters['tags']]
                query = query.filter(or_(*tag_conditions))
        
        # Apply sorting
        sort_column = getattr(Transaction, sort_by, Transaction.date)
        if order == 'desc':
            query = query.order_by(desc(sort_column))
        else:
            query = query.order_by(asc(sort_column))
        
        # Apply pagination
        if offset:
            query = query.offset(offset)
        if limit:
            query = query.limit(limit)
        
        return query.all()
    
    def update(self, transaction_id: int, **kwargs) -> Optional[Transaction]:
        """Update transaction fields."""
        transaction = self.get(transaction_id)
        if transaction:
            for key, value in kwargs.items():
                if hasattr(transaction, key):
                    setattr(transaction, key, value)
            self.session.commit()
            self.session.refresh(transaction)
        return transaction
    
    def delete(self, transaction_id: int) -> bool:
        """Delete a transaction."""
        transaction = self.get(transaction_id)
        if transaction:
            self.session.delete(transaction)
            self.session.commit()
            return True
        return False
    
    def count(self, filters: Optional[Dict[str, Any]] = None) -> int:
        """Count transactions with optional filters."""
        query = self.session.query(Transaction)
        if filters:
            # Apply same filters as get_all
            if 'start_date' in filters and 'end_date' in filters:
                query = query.filter(
                    and_(
                        Transaction.date >= filters['start_date'],
                        Transaction.date <= filters['end_date']
                    )
                )
            if 'category_ids' in filters and filters['category_ids']:
                query = query.filter(Transaction.category_id.in_(filters['category_ids']))
            if 'type' in filters:
                query = query.filter(Transaction.type == filters['type'])
        return query.count()


class CategoryRepository:
    """Repository for Category operations."""
    
    def __init__(self, session):
        self.session = session
    
    def create(self, category: Category) -> Category:
        """Create a new category."""
        self.session.add(category)
        self.session.commit()
        self.session.refresh(category)
        return category
    
    def get(self, category_id: int) -> Optional[Category]:
        """Get category by ID."""
        return self.session.query(Category).filter_by(id=category_id).first()
    
    def get_by_name(self, name: str) -> Optional[Category]:
        """Get category by name."""
        return self.session.query(Category).filter_by(name=name).first()
    
    def get_all(self, category_type: Optional[str] = None) -> List[Category]:
        """Get all categories, optionally filtered by type."""
        query = self.session.query(Category)
        if category_type:
            query = query.filter(Category.type == category_type)
        return query.order_by(Category.name).all()
    
    def get_grouped_by_type(self) -> Dict[str, List[Category]]:
        """Get categories grouped by type."""
        all_categories = self.get_all()
        grouped = {'income': [], 'expense': []}
        for category in all_categories:
            if category.type in grouped:
                grouped[category.type].append(category)
        return grouped
    
    def update(self, category_id: int, **kwargs) -> Optional[Category]:
        """Update category fields."""
        category = self.get(category_id)
        if category:
            for key, value in kwargs.items():
                if hasattr(category, key):
                    setattr(category, key, value)
            self.session.commit()
            self.session.refresh(category)
        return category
    
    def delete(self, category_id: int) -> bool:
        """Delete a category."""
        category = self.get(category_id)
        if category:
            self.session.delete(category)
            self.session.commit()
            return True
        return False
    
    def has_transactions(self, category_id: int) -> bool:
        """Check if category has associated transactions."""
        count = self.session.query(Transaction).filter_by(category_id=category_id).count()
        return count > 0


class BudgetRepository:
    """Repository for Budget operations."""
    
    def __init__(self, session):
        self.session = session
    
    def create(self, budget: Budget) -> Budget:
        """Create a new budget."""
        self.session.add(budget)
        self.session.commit()
        self.session.refresh(budget)
        return budget
    
    def get(self, budget_id: int) -> Optional[Budget]:
        """Get budget by ID."""
        return self.session.query(Budget).filter_by(id=budget_id).first()
    
    def get_by_category(self, category_id: int, period_start: date) -> Optional[Budget]:
        """Get budget for a specific category and period."""
        return self.session.query(Budget).filter_by(
            category_id=category_id,
            period_start=period_start
        ).first()
    
    def get_all(self) -> List[Budget]:
        """Get all budgets."""
        return self.session.query(Budget).order_by(Budget.period_start.desc()).all()
    
    def get_active_budgets(self, current_date: date) -> List[Budget]:
        """Get budgets active for the current period."""
        return self.session.query(Budget).filter(
            Budget.period_start <= current_date
        ).all()
    
    def update(self, budget_id: int, **kwargs) -> Optional[Budget]:
        """Update budget fields."""
        budget = self.get(budget_id)
        if budget:
            for key, value in kwargs.items():
                if hasattr(budget, key):
                    setattr(budget, key, value)
            self.session.commit()
            self.session.refresh(budget)
        return budget
    
    def delete(self, budget_id: int) -> bool:
        """Delete a budget."""
        budget = self.get(budget_id)
        if budget:
            self.session.delete(budget)
            self.session.commit()
            return True
        return False


class RecurringRuleRepository:
    """Repository for RecurringRule operations."""
    
    def __init__(self, session):
        self.session = session
    
    def create(self, rule: RecurringRule) -> RecurringRule:
        """Create a new recurring rule."""
        self.session.add(rule)
        self.session.commit()
        self.session.refresh(rule)
        return rule
    
    def get(self, rule_id: int) -> Optional[RecurringRule]:
        """Get recurring rule by ID."""
        return self.session.query(RecurringRule).filter_by(id=rule_id).first()
    
    def get_all(self, active_only: bool = True) -> List[RecurringRule]:
        """Get all recurring rules."""
        query = self.session.query(RecurringRule)
        if active_only:
            query = query.filter(RecurringRule.is_active == True)
        return query.order_by(RecurringRule.next_date).all()
    
    def get_due_rules(self, current_date: date) -> List[RecurringRule]:
        """Get rules that are due for processing."""
        return self.session.query(RecurringRule).filter(
            and_(
                RecurringRule.is_active == True,
                RecurringRule.next_date <= current_date
            )
        ).all()
    
    def update(self, rule_id: int, **kwargs) -> Optional[RecurringRule]:
        """Update recurring rule fields."""
        rule = self.get(rule_id)
        if rule:
            for key, value in kwargs.items():
                if hasattr(rule, key):
                    setattr(rule, key, value)
            self.session.commit()
            self.session.refresh(rule)
        return rule
    
    def delete(self, rule_id: int) -> bool:
        """Delete a recurring rule."""
        rule = self.get(rule_id)
        if rule:
            self.session.delete(rule)
            self.session.commit()
            return True
        return False


class SettingsRepository:
    """Repository for Settings operations."""
    
    def __init__(self, session):
        self.session = session
    
    def get(self, key: str) -> Optional[str]:
        """Get setting value by key."""
        setting = self.session.query(Setting).filter_by(key=key).first()
        return setting.value if setting else None
    
    def set(self, key: str, value: str) -> Setting:
        """Set or update a setting."""
        setting = self.session.query(Setting).filter_by(key=key).first()
        if setting:
            setting.value = value
        else:
            setting = Setting(key=key, value=value)
            self.session.add(setting)
        self.session.commit()
        self.session.refresh(setting)
        return setting
    
    def get_all(self) -> Dict[str, str]:
        """Get all settings as a dictionary."""
        settings = self.session.query(Setting).all()
        return {s.key: s.value for s in settings}
    
    def delete(self, key: str) -> bool:
        """Delete a setting."""
        setting = self.session.query(Setting).filter_by(key=key).first()
        if setting:
            self.session.delete(setting)
            self.session.commit()
            return True
        return False
