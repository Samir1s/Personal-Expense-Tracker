"""
Property-based tests for budget persistence.

Feature: expense-tracker
"""

import pytest
from hypothesis import given, strategies as st
from datetime import date
from decimal import Decimal
from db.models import Budget, Category
from db.session import DatabaseManager
import tempfile
import os


@st.composite
def valid_budget_data(draw):
    """Generate valid budget data for property testing."""
    return {
        'amount': draw(st.decimals(
            min_value=Decimal('0.01'),
            max_value=Decimal('999999.99'),
            places=2
        )),
        'period_start': draw(st.dates(
            min_value=date(2020, 1, 1),
            max_value=date(2030, 12, 31)
        )),
        'period_type': draw(st.sampled_from(['monthly', 'yearly']))
    }


@pytest.fixture
def db_session():
    """Create a temporary database for testing."""
    fd, path = tempfile.mkstemp(suffix='.db')
    os.close(fd)
    
    db_manager = DatabaseManager(path)
    db_manager.initialize()
    session = db_manager.get_session()
    
    yield session
    
    session.close()
    db_manager.close()
    os.unlink(path)


@pytest.fixture
def test_category(db_session):
    """Create a test category for budgets."""
    category = Category(name='Test Budget Category', type='expense')
    db_session.add(category)
    db_session.commit()
    return category


# Feature: expense-tracker, Property 20: Budget persistence round-trip
@given(budget_data=valid_budget_data())
@pytest.mark.property
def test_budget_persistence_round_trip(budget_data, db_session, test_category):
    """
    Property 20: Budget persistence round-trip
    
    For any valid budget (category, amount, period), creating the budget 
    and retrieving it should return equivalent data.
    
    Validates: Requirements 5.1
    """
    # Create budget
    budget = Budget(
        category_id=test_category.id,
        amount=budget_data['amount'],
        period_start=budget_data['period_start'],
        period_type=budget_data['period_type']
    )
    
    db_session.add(budget)
    db_session.commit()
    budget_id = budget.id
    
    # Clear session to force reload
    db_session.expire_all()
    
    # Retrieve budget
    retrieved = db_session.query(Budget).filter_by(id=budget_id).first()
    
    # Verify all fields are preserved
    assert retrieved is not None
    assert retrieved.category_id == test_category.id
    assert retrieved.amount == budget_data['amount']
    assert retrieved.period_start == budget_data['period_start']
    assert retrieved.period_type == budget_data['period_type']
