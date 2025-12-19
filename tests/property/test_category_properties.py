"""
Property-based tests for category persistence.

Feature: expense-tracker
"""

import pytest
from hypothesis import given, strategies as st
from db.models import Category
from db.session import DatabaseManager
import tempfile
import os


# Hypothesis strategies
@st.composite
def valid_category_data(draw):
    """Generate valid category data for property testing."""
    category_type = draw(st.sampled_from(['income', 'expense']))
    name = draw(st.text(min_size=1, max_size=100, alphabet=st.characters(blacklist_characters=['\x00'])))
    return {
        'name': name.strip() or 'Default',  # Ensure non-empty after strip
        'type': category_type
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


# Feature: expense-tracker, Property 10: Category persistence round-trip
@given(category_data=valid_category_data())
@pytest.mark.property
def test_category_persistence_round_trip(category_data, db_session):
    """
    Property 10: Category persistence round-trip
    
    For any valid category (name and type), creating the category and 
    then retrieving it should return equivalent data.
    
    Validates: Requirements 3.1
    """
    # Create category with unique name to avoid conflicts
    unique_name = f"{category_data['name']}_{id(category_data)}"
    
    category = Category(
        name=unique_name,
        type=category_data['type']
    )
    
    db_session.add(category)
    db_session.commit()
    category_id = category.id
    
    # Clear session to force reload
    db_session.expire_all()
    
    # Retrieve category
    retrieved = db_session.query(Category).filter_by(id=category_id).first()
    
    # Verify all fields are preserved
    assert retrieved is not None
    assert retrieved.name == unique_name
    assert retrieved.type == category_data['type']
