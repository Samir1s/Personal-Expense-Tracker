"""
Property-based tests for transaction persistence.

Feature: expense-tracker
"""

import pytest
from hypothesis import given, strategies as st
from datetime import date, timedelta
from decimal import Decimal
from db.models import Transaction, Category
from db.session import DatabaseManager
import tempfile
import os


# Hypothesis strategies for generating test data
@st.composite
def valid_transaction_data(draw):
    """Generate valid transaction data for property testing."""
    return {
        'date': draw(st.dates(
            min_value=date(2020, 1, 1),
            max_value=date.today()
        )),
        'amount': draw(st.decimals(
            min_value=Decimal('0.01'),
            max_value=Decimal('999999.99'),
            places=2
        )),
        'type': draw(st.sampled_from(['income', 'expense'])),
        'payment_method': draw(st.one_of(
            st.none(),
            st.sampled_from(['cash', 'credit_card', 'debit_card', 'bank_transfer'])
        )),
        'tags': draw(st.one_of(
            st.none(),
            st.text(min_size=1, max_size=100)
        )),
        'note': draw(st.one_of(
            st.none(),
            st.text(min_size=1, max_size=500)
        ))
    }


@pytest.fixture
def db_session():
    """Create a temporary database for testing."""
    # Create temporary database file
    fd, path = tempfile.mkstemp(suffix='.db')
    os.close(fd)
    
    # Initialize database
    db_manager = DatabaseManager(path)
    db_manager.initialize()
    session = db_manager.get_session()
    
    yield session
    
    # Cleanup
    session.close()
    db_manager.close()
    os.unlink(path)


@pytest.fixture
def test_category(db_session):
    """Create a test category."""
    category = Category(name='Test Category', type='expense')
    db_session.add(category)
    db_session.commit()
    return category


# Feature: expense-tracker, Property 1: Transaction persistence round-trip
@given(transaction_data=valid_transaction_data())
@pytest.mark.property
def test_transaction_persistence_round_trip(transaction_data, db_session, test_category):
    """
    Property 1: Transaction persistence round-trip
    
    For any valid transaction data (date, amount, type, category), 
    creating a transaction and then retrieving it by ID should return 
    equivalent data with all fields preserved.
    
    Validates: Requirements 1.1
    """
    # Create transaction
    transaction = Transaction(
        date=transaction_data['date'],
        amount=transaction_data['amount'],
        type=transaction_data['type'],
        category_id=test_category.id,
        payment_method=transaction_data['payment_method'],
        tags=transaction_data['tags'],
        note=transaction_data['note']
    )
    
    db_session.add(transaction)
    db_session.commit()
    transaction_id = transaction.id
    
    # Clear session to force reload from database
    db_session.expire_all()
    
    # Retrieve transaction
    retrieved = db_session.query(Transaction).filter_by(id=transaction_id).first()
    
    # Verify all fields are preserved
    assert retrieved is not None
    assert retrieved.date == transaction_data['date']
    assert retrieved.amount == transaction_data['amount']
    assert retrieved.type == transaction_data['type']
    assert retrieved.category_id == test_category.id
    assert retrieved.payment_method == transaction_data['payment_method']
    assert retrieved.tags == transaction_data['tags']
    assert retrieved.note == transaction_data['note']
