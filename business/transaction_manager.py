"""
Transaction management business logic.

Handles transaction operations with validation and business rules.
"""

from typing import List, Optional, Dict, Any
from datetime import date
from decimal import Decimal
from db.models import Transaction, Category
from db.repository import TransactionRepository, CategoryRepository
from business.validators import Validators, ValidationResult


class TransactionManager:
    """Manages transaction operations with business logic."""
    
    def __init__(self, session):
        self.session = session
        self.transaction_repo = TransactionRepository(session)
        self.category_repo = CategoryRepository(session)
    
    def create_transaction(self, date_value: any, amount: any, trans_type: str,
                          category_id: int, payment_method: Optional[str] = None,
                          tags: Optional[str] = None, note: Optional[str] = None) -> tuple[Optional[Transaction], ValidationResult]:
        """
        Create a new transaction with validation.
        
        Args:
            date_value: Transaction date
            amount: Transaction amount
            trans_type: 'income' or 'expense'
            category_id: Category ID
            payment_method: Payment method (optional)
            tags: Comma-separated tags (optional)
            note: Additional notes (optional)
            
        Returns:
            Tuple of (Transaction object or None, ValidationResult)
        """
        # Validate transaction data
        data = {
            'date': date_value,
            'amount': amount,
            'type': trans_type,
            'category_id': category_id
        }
        
        validation = Validators.validate_transaction_data(data)
        if not validation.is_valid:
            return None, validation
        
        # Validate category exists and matches type
        category = self.category_repo.get(category_id)
        if not category:
            return None, ValidationResult(False, "Category not found")
        
        type_validation = Validators.validate_category_transaction_match(
            category.type, trans_type
        )
        if not type_validation.is_valid:
            return None, type_validation
        
        # Parse date
        parsed_date = Validators.parse_date(date_value)
        if not parsed_date:
            return None, ValidationResult(False, "Invalid date format")
        
        # Convert amount to Decimal
        try:
            amount_decimal = Decimal(str(amount))
        except:
            return None, ValidationResult(False, "Invalid amount")
        
        # Create transaction
        transaction = Transaction(
            date=parsed_date,
            amount=amount_decimal,
            type=trans_type,
            category_id=category_id,
            payment_method=payment_method,
            tags=tags,
            note=note
        )
        
        created_transaction = self.transaction_repo.create(transaction)
        return created_transaction, ValidationResult(True)
    
    def update_transaction(self, transaction_id: int, **kwargs) -> tuple[Optional[Transaction], ValidationResult]:
        """
        Update an existing transaction with validation.
        
        Args:
            transaction_id: ID of transaction to update
            **kwargs: Fields to update
            
        Returns:
            Tuple of (Transaction object or None, ValidationResult)
        """
        # Get existing transaction
        transaction = self.transaction_repo.get(transaction_id)
        if not transaction:
            return None, ValidationResult(False, "Transaction not found")
        
        # Validate updates
        if 'date' in kwargs:
            date_validation = Validators.validate_date(kwargs['date'])
            if not date_validation.is_valid:
                return None, date_validation
            kwargs['date'] = Validators.parse_date(kwargs['date'])
        
        if 'amount' in kwargs:
            amount_validation = Validators.validate_amount(kwargs['amount'])
            if not amount_validation.is_valid:
                return None, amount_validation
            kwargs['amount'] = Decimal(str(kwargs['amount']))
        
        if 'category_id' in kwargs:
            category = self.category_repo.get(kwargs['category_id'])
            if not category:
                return None, ValidationResult(False, "Category not found")
            
            trans_type = kwargs.get('type', transaction.type)
            type_validation = Validators.validate_category_transaction_match(
                category.type, trans_type
            )
            if not type_validation.is_valid:
                return None, type_validation
        
        # Update transaction
        updated_transaction = self.transaction_repo.update(transaction_id, **kwargs)
        return updated_transaction, ValidationResult(True)
    
    def delete_transaction(self, transaction_id: int) -> ValidationResult:
        """
        Delete a transaction.
        
        Args:
            transaction_id: ID of transaction to delete
            
        Returns:
            ValidationResult indicating success or failure
        """
        success = self.transaction_repo.delete(transaction_id)
        if success:
            return ValidationResult(True)
        return ValidationResult(False, "Transaction not found")
    
    def get_transaction(self, transaction_id: int) -> Optional[Transaction]:
        """Get a transaction by ID."""
        return self.transaction_repo.get(transaction_id)
    
    def get_transactions(self, filters: Optional[Dict[str, Any]] = None,
                        sort_by: str = 'date', order: str = 'desc',
                        page: Optional[int] = None, page_size: int = 100) -> List[Transaction]:
        """
        Get transactions with filtering, sorting, and pagination.
        
        Args:
            filters: Dictionary of filter criteria
            sort_by: Column to sort by
            order: 'asc' or 'desc'
            page: Page number (1-indexed)
            page_size: Number of results per page
            
        Returns:
            List of Transaction objects
        """
        offset = None
        if page is not None and page > 0:
            offset = (page - 1) * page_size
        
        return self.transaction_repo.get_all(
            filters=filters,
            sort_by=sort_by,
            order=order,
            limit=page_size,
            offset=offset
        )
    
    def get_transaction_count(self, filters: Optional[Dict[str, Any]] = None) -> int:
        """Get count of transactions matching filters."""
        return self.transaction_repo.count(filters)
    
    def validate_transaction_data(self, data: dict) -> ValidationResult:
        """Validate transaction data without creating."""
        return Validators.validate_transaction_data(data)
