"""
Personal Expense Tracker - Main Application Entry Point

A desktop application for tracking personal income and expenses with
budgeting, reporting, and data management features.
"""

import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt


def main():
    """Initialize and run the Personal Expense Tracker application."""
    # Enable high DPI scaling
    QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )
    
    # Create application instance
    app = QApplication(sys.argv)
    app.setApplicationName("Personal Expense Tracker")
    app.setOrganizationName("ExpenseTracker")
    app.setApplicationVersion("1.0.0")
    
    # Initialize database
    from db.session import get_db_manager
    db_manager = get_db_manager()
    print(f"Database initialized at: {db_manager.db_path}")
    
    # Create and show main window
    from gui.main_window import MainWindow
    main_window = MainWindow(db_manager)
    main_window.show()
    
    print("Personal Expense Tracker - Application started")
    
    # Start event loop
    try:
        sys.exit(app.exec())
    finally:
        # Cleanup database connection
        db_manager.close()


if __name__ == "__main__":
    main()
