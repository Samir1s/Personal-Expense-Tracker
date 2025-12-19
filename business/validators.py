"""
Validation logic for Personal Expense Tracker.

Provides validation methods for all user inputs.
"""

from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from typing import Optional, Tuple
from dateutil import parser as date_parser


class ValidationResult:
    """Result of a validation operation."""
    
    def __init__(self, is_valid: bool, error_message: Optional[str] = None):
        self.is_valid = is_valid
        self.error_message = error_message
    
    def __bool__(self):
        return self.is_valid
    
    def __repr__(self):
        return f"ValidationResult(is_valid={self.is_valid}, error_message={self.error_message})"


class Validators:
    """Static validation methods for application data."""
    
    @staticmethod
    def validate_amount(amount: any, transaction_type: Optional[str] = None) -> ValidationResult:
        """
        Validate transaction amount.
        
        Args:
            amount: Amount to validate
            transaction_type: 'income' or 'expense' (optional)
            
        Returns:
            ValidationResult with validation status and error message
        """
        # Check if amount can be converted to Decimal
        try:
            if isinstance(amount, str):
                amount_decimal = Decimal(amount.strip())
            elif isinstance(amount, (int, float)):
                amount_decimal = Decimal(str(amount))
            elif isinstance(amount, Decimal):
                amount_decimal = amount
            else:
                return ValidationResult(False, "Amount must be a number")
        except (InvalidOperation, ValueError):
            return ValidationResult(False, "Amount must be a valid number")
        
        # Check if amount is positive
        if amount_decimal <= 0:
            return ValidationResult(False, "Amount must be greater than zero")
        
        # Check decimal places (max 2)
        if amount_decimal.as_tuple().exponent < -2:
            return ValidationResult(False, "Amount can have at most 2 decimal places")
        
        # Check reasonable maximum
        if amount_decimal > Decimal('999999.99'):
            return ValidationResult(False, "Amount exceeds maximum allowed value")
        
        return ValidationResult(True)
    
    @staticmethod
    def validate_date(date_value: any, allow_future: bool = False) -> ValidationResult:
        """
        Validate date input.
        
        Args:
            date_value: Date to validate (can be string, date, or datetime)
            allow_future: Whether to allow future dates
            
        Returns:
            ValidationResult with validation status and error message
        """
        # Try to parse date
        try:
            if isinstance(date_value, date):
                parsed_date = date_value
            elif isinstance(date_value, datetime):
                parsed_date = date_value.date()
            elif isinstance(date_value, str):
                # Try multiple common formats
                parsed_datetime = date_parser.parse(date_value, fuzzy=False)
                parsed_date = parsed_datetime.date()
            else:
                return ValidationResult(False, "Date must be a valid date string or date object")
        except (ValueError, TypeError, date_parser.ParserError):
            return ValidationResult(False, "Invalid date format. Use YYYY-MM-DD, MM/DD/YYYY, or DD-MM-YYYY")
        
        # Check if date is not in the future (unless allowed)
        if not allow_future and parsed_date > date.today():
            return ValidationResult(False, "Date cannot be in the future")
        
        # Check reasonable date range
        if parsed_date.year < 1900:
            return ValidationResult(False, "Date is too far in the past")
        if parsed_date.year > 2100:
            return ValidationResult(False, "Date is too far in the future")
        
        return ValidationResult(True)
    
    @staticmethod
    def parse_date(date_value: any) -> Optional[date]:
        """
        Parse date from various formats.
        
        Args:
            date_value: Date to parse
            
        Returns:
            Parsed date object or None if invalid
        """
        validation = Validators.validate_date(date_value, allow_future=True)
        if not validation.is_valid:
            return None
        
        if isinstance(date_value, date):
            return date_value
        elif isinstance(date_value, datetime):
            return date_value.date()
        elif isinstance(date_value, str):
            try:
                return date_parser.parse(date_value, fuzzy=False).date()
            except:
                return None
        return None
    
    @staticmethod
    def validate_category_transaction_match(category_type: str, transaction_type: str) -> ValidationResult:
        """
        Validate that category type matches transaction type.
        
        Args:
            category_type: 'income' or 'expense'
            transaction_type: 'income' or 'expense'
            
        Returns:
            ValidationResult with validation status and error message
        """
        if category_type not in ['income', 'expense']:
            return ValidationResult(False, "Category type must be 'income' or 'expense'")
        
        if transaction_type not in ['income', 'expense']:
            return ValidationResult(False, "Transaction type must be 'income' or 'expense'")
        
        if category_type != transaction_type:
            return ValidationResult(
                False, 
                f"Cannot assign {category_type} category to {transaction_type} transaction"
            )
        
        return ValidationResult(True)
    
    @staticmethod
    def validate_required_field(value: any, field_name: str) -> ValidationResult:
        """
        Validate that a required field has a value.
        
        Args:
            value: Value to check
            field_name: Name of the field for error message
            
        Returns:
            ValidationResult with validation status and error message
        """
        if value is None or (isinstance(value, str) and not value.strip()):
            return ValidationResult(False, f"{field_name} is required")
        return ValidationResult(True)
    
    @staticmethod
    def validate_transaction_data(data: dict) -> ValidationResult:
        """
        Validate complete transaction data.
        
        Args:
            data: Dictionary containing transaction fields
            
        Returns:
            ValidationResult with validation status and error message
        """
        # Validate required fields
        required_fields = ['date', 'amount', 'type', 'category_id']
        for field in required_fields:
            if field not in data or data[field] is None:
                return ValidationResult(False, f"Missing required field: {field}")
        
        # Validate date
        date_validation = Validators.validate_date(data['date'])
        if not date_validation.is_valid:
            return date_validation
        
        # Validate amount
        amount_validation = Validators.validate_amount(data['amount'], data['type'])
        if not amount_validation.is_valid:
            return amount_validation
        
        # Validate type
        if data['type'] not in ['income', 'expense']:
            return ValidationResult(False, "Transaction type must be 'income' or 'expense'")
        
        return ValidationResult(True)
    
    @staticmethod
    def validate_category_data(data: dict) -> ValidationResult:
        """
        Validate category data.
        
        Args:
            data: Dictionary containing category fields
            
        Returns:
            ValidationResult with validation status and error message
        """
        # Validate name
        name_validation = Validators.validate_required_field(data.get('name'), 'Category name')
        if not name_validation.is_valid:
            return name_validation
        
        # Validate type
        if data.get('type') not in ['income', 'expense']:
            return ValidationResult(False, "Category type must be 'income' or 'expense'")
        
        return ValidationResult(True)
    
    @staticmethod
    def validate_budget_data(data: dict) -> ValidationResult:
        """
        Validate budget data.
        
        Args:
            data: Dictionary containing budget fields
            
        Returns:
            ValidationResult with validation status and error message
        """
        # Validate required fields
        required_fields = ['category_id', 'amount', 'period_start']
        for field in required_fields:
            if field not in data or data[field] is None:
                return ValidationResult(False, f"Missing required field: {field}")
        
        # Validate amount
        amount_validation = Validators.validate_amount(data['amount'])
        if not amount_validation.is_valid:
            return amount_validation
        
        # Validate period_start
        date_validation = Validators.validate_date(data['period_start'], allow_future=True)
        if not date_validation.is_valid:
            return date_validation
        
        return ValidationResult(True)
