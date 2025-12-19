"""
Database session management for Personal Expense Tracker.

This module handles database connection, session creation, and initialization.
"""

import os
from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session
from db.models import Base, Category, Setting


class DatabaseManager:
    """Manages database connection and session lifecycle."""
    
    def __init__(self, db_path=None):
        """
        Initialize database manager.
        
        Args:
            db_path: Path to SQLite database file. If None, uses default location.
        """
        if db_path is None:
            # Default to user's home directory
            home = Path.home()
            app_dir = home / '.expense_tracker'
            app_dir.mkdir(exist_ok=True)
            db_path = app_dir / 'expense_tracker.db'
        
        self.db_path = db_path
        self.engine = None
        self.session_factory = None
        self.Session = None
        
    def initialize(self):
        """Initialize database connection and create tables if needed."""
        # Create engine
        self.engine = create_engine(
            f'sqlite:///{self.db_path}',
            echo=False,  # Set to True for SQL debugging
            connect_args={'check_same_thread': False}  # Allow multi-threaded access
        )
        
        # Create session factory
        self.session_factory = sessionmaker(bind=self.engine)
        self.Session = scoped_session(self.session_factory)
        
        # Create all tables
        Base.metadata.create_all(self.engine)
        
        # Initialize default data if this is a new database
        self._initialize_default_data()
        
    def _initialize_default_data(self):
        """Create default categories and settings for new database."""
        session = self.Session()
        try:
            # Check if categories already exist
            existing_categories = session.query(Category).count()
            if existing_categories == 0:
                # Create default categories
                default_categories = [
                    Category(name='Uncategorized Income', type='income'),
                    Category(name='Uncategorized Expense', type='expense'),
                    Category(name='Salary', type='income'),
                    Category(name='Groceries', type='expense'),
                    Category(name='Utilities', type='expense'),
                    Category(name='Transportation', type='expense'),
                    Category(name='Entertainment', type='expense'),
                ]
                session.add_all(default_categories)
            
            # Check if settings already exist
            existing_settings = session.query(Setting).count()
            if existing_settings == 0:
                # Create default settings
                default_settings = [
                    Setting(key='currency', value='USD'),
                    Setting(key='theme', value='light'),
                    Setting(key='date_format', value='%Y-%m-%d'),
                ]
                session.add_all(default_settings)
            
            session.commit()
        except Exception as e:
            session.rollback()
            raise e
        finally:
            session.close()
    
    def get_session(self):
        """
        Get a new database session.
        
        Returns:
            SQLAlchemy session object
        """
        return self.Session()
    
    def close(self):
        """Close database connection and cleanup."""
        if self.Session:
            self.Session.remove()
        if self.engine:
            self.engine.dispose()


# Global database manager instance
_db_manager = None


def get_db_manager(db_path=None):
    """
    Get or create the global database manager instance.
    
    Args:
        db_path: Path to database file (only used on first call)
        
    Returns:
        DatabaseManager instance
    """
    global _db_manager
    if _db_manager is None:
        _db_manager = DatabaseManager(db_path)
        _db_manager.initialize()
    return _db_manager


def get_session():
    """
    Get a database session from the global manager.
    
    Returns:
        SQLAlchemy session object
    """
    return get_db_manager().get_session()
