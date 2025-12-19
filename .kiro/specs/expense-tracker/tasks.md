# Implementation Plan - Personal Expense Tracker

## Task List

- [x] 1. Set up project structure and dependencies



  - Create directory structure (db/, business/, gui/, utils/, tests/)
  - Create requirements.txt with all dependencies (PySide6, SQLAlchemy, pandas, matplotlib, hypothesis, pytest)
  - Create app.py entry point with basic application initialization
  - Set up .gitignore for Python projects
  - _Requirements: All_



- [ ] 2. Implement database models and schema
  - Create SQLAlchemy models for Transaction, Category, Budget, RecurringRule, and Setting
  - Define relationships between models
  - Create database session management utilities
  - Implement database initialization with schema creation


  - _Requirements: 1.1, 2.1, 3.1, 4.1, 5.1, 10.3_



- [ ] 2.1 Write property test for transaction persistence
  - **Property 1: Transaction persistence round-trip**



  - **Validates: Requirements 1.1**


- [x] 2.2 Write property test for category persistence


  - **Property 10: Category persistence round-trip**
  - **Validates: Requirements 3.1**

- [ ] 2.3 Write property test for budget persistence
  - **Property 20: Budget persistence round-trip**
  - **Validates: Requirements 5.1**

- [x] 2.4 Write property test for recurring rule persistence

  - **Property 15: Recurring rule persistence**
  - **Validates: Requirements 4.1**



- [ ] 3. Create data access layer (repositories)
  - Implement TransactionRepository with CRUD operations
  - Implement CategoryRepository with CRUD operations
  - Implement BudgetRepository with CRUD operations
  - Implement RecurringRuleRepository with CRUD operations
  - Implement SettingsRepository for key-value storage

  - Add filtering and sorting capabilities to repositories
  - _Requirements: 1.1, 2.2, 3.1, 4.1, 5.1, 6.1-6.5, 10.3_


- [ ] 3.1 Write property test for settings persistence
  - **Property 43: Settings persistence round-trip**
  - **Validates: Requirements 10.3, 10.4**


- [ ] 4. Implement validation logic
  - Create Validators class with static validation methods

  - Implement amount validation (numeric, non-negative for expenses)
  - Implement date validation (valid format, not in future)
  - Implement category-transaction type matching validation

  - Implement decimal amount validation (up to 2 decimal places)
  - _Requirements: 1.2, 1.4, 3.2, 11.1-11.5_


- [ ] 4.1 Write property test for invalid amount rejection
  - **Property 2: Invalid amount rejection**
  - **Validates: Requirements 1.2**


- [x] 4.2 Write property test for future date rejection

  - **Property 4: Future date rejection**
  - **Validates: Requirements 1.4**

- [ ] 4.3 Write property test for category-transaction type matching
  - **Property 11: Category-transaction type matching**
  - **Validates: Requirements 3.2**

- [x] 4.4 Write property test for date format parsing

  - **Property 48: Date format parsing flexibility**
  - **Validates: Requirements 11.4**


- [ ] 4.5 Write property test for decimal amount acceptance
  - **Property 49: Decimal amount acceptance**
  - **Validates: Requirements 11.5**


- [ ] 4.6 Write property test for validation error messages
  - **Property 46: Validation error messages**
  - **Validates: Requirements 11.2**

- [ ] 4.7 Write property test for invalid data save prevention
  - **Property 47: Invalid data save prevention**
  - **Validates: Requirements 11.3**

- [ ] 5. Create TransactionManager business logic
  - Implement create_transaction with validation
  - Implement update_transaction with validation
  - Implement delete_transaction
  - Implement get_transaction and get_transactions with filtering
  - Integrate with TransactionRepository
  - _Requirements: 1.1-1.5, 2.1-2.4, 6.1-6.5_

- [ ] 5.1 Write property test for optional fields independence
  - **Property 3: Optional fields independence**
  - **Validates: Requirements 1.3**

- [ ] 5.2 Write property test for edit round-trip consistency
  - **Property 7: Edit round-trip consistency**
  - **Validates: Requirements 2.2**

- [ ] 5.3 Write property test for delete removes from database
  - **Property 8: Delete removes from database**
  - **Validates: Requirements 2.4**

- [ ] 6. Create BudgetManager business logic
  - Implement create_budget, update_budget, delete_budget
  - Implement calculate_spending for category and period
  - Implement get_budget_status with spent, remaining, and percentage
  - Implement check_budget_alerts for exceeded budgets
  - Handle budget period resets
  - _Requirements: 5.1-5.5_

- [ ] 6.1 Write property test for budget spending calculation
  - **Property 21: Budget spending calculation accuracy**
  - **Validates: Requirements 5.2**

- [ ] 6.2 Write property test for budget alert triggering
  - **Property 22: Budget alert triggering**
  - **Validates: Requirements 5.3**

- [ ] 6.3 Write property test for budget status calculation
  - **Property 23: Budget status calculation completeness**
  - **Validates: Requirements 5.4**

- [ ] 6.4 Write property test for budget period reset
  - **Property 24: Budget period reset**
  - **Validates: Requirements 5.5**

- [ ] 6.5 Write property test for delete updates budget calculations
  - **Property 9: Delete updates budget calculations**
  - **Validates: Requirements 2.4**

- [ ] 7. Create RecurringManager business logic
  - Implement create_recurring_rule, update_recurring_rule, delete_recurring_rule
  - Implement calculate_next_occurrence for all frequencies
  - Implement process_due_recurring_transactions
  - Ensure edit only affects future occurrences
  - Ensure delete preserves existing transactions
  - _Requirements: 4.1-4.5_

- [ ] 7.1 Write property test for recurring transaction generation
  - **Property 16: Recurring transaction generation**
  - **Validates: Requirements 4.2**

- [ ] 7.2 Write property test for next occurrence calculation
  - **Property 17: Next occurrence calculation correctness**
  - **Validates: Requirements 4.3**

- [ ] 7.3 Write property test for recurring edit preserves history
  - **Property 18: Recurring edit preserves history**
  - **Validates: Requirements 4.4**

- [ ] 7.4 Write property test for recurring deletion stops generation
  - **Property 19: Recurring deletion stops generation**
  - **Validates: Requirements 4.5**

- [ ] 8. Implement category management logic
  - Add category creation, editing, and deletion to TransactionManager
  - Implement category grouping by type
  - Handle referential integrity for category deletion
  - Implement cascading updates for category name changes
  - _Requirements: 3.1-3.5_

- [ ] 8.1 Write property test for category grouping
  - **Property 12: Category grouping correctness**
  - **Validates: Requirements 3.3**

- [ ] 8.2 Write property test for category deletion referential integrity
  - **Property 13: Category deletion referential integrity**
  - **Validates: Requirements 3.4**

- [ ] 8.3 Write property test for category name update cascades
  - **Property 14: Category name update cascades**
  - **Validates: Requirements 3.5**

- [ ] 9. Implement filtering logic
  - Create filter classes for date range, category, tags, and amount
  - Implement filter composition for multiple simultaneous filters
  - Integrate filters with TransactionRepository queries
  - _Requirements: 6.1-6.5_

- [ ] 9.1 Write property test for date range filter
  - **Property 25: Date range filter correctness**
  - **Validates: Requirements 6.1**

- [ ] 9.2 Write property test for category filter
  - **Property 26: Category filter correctness**
  - **Validates: Requirements 6.2**

- [ ] 9.3 Write property test for tag filter
  - **Property 27: Tag filter correctness**
  - **Validates: Requirements 6.3**

- [ ] 9.4 Write property test for amount range filter
  - **Property 28: Amount range filter correctness**
  - **Validates: Requirements 6.4**

- [ ] 9.5 Write property test for multiple filter composition
  - **Property 29: Multiple filter composition**
  - **Validates: Requirements 6.5**

- [ ] 10. Create ReportGenerator business logic
  - Implement generate_monthly_summary with income, expenses, and net balance
  - Implement generate_category_breakdown
  - Implement generate_trend_data with configurable intervals
  - Apply date range filtering to all reports
  - _Requirements: 7.1-7.4_

- [ ] 10.1 Write property test for monthly summary calculation
  - **Property 30: Monthly summary calculation accuracy**
  - **Validates: Requirements 7.1**

- [ ] 10.2 Write property test for category breakdown accuracy
  - **Property 31: Category breakdown accuracy**
  - **Validates: Requirements 7.2**

- [ ] 10.3 Write property test for trend data calculation
  - **Property 32: Trend data calculation accuracy**
  - **Validates: Requirements 7.3**

- [ ] 10.4 Write property test for report date range filtering
  - **Property 33: Report date range filtering**
  - **Validates: Requirements 7.4**

- [ ] 11. Implement import/export utilities
  - Create CSV import with validation and error reporting
  - Create CSV export with all transaction fields
  - Create JSON export with valid JSON structure
  - Apply active filters to export operations
  - _Requirements: 8.1-8.5_

- [ ] 11.1 Write property test for CSV import-export round-trip
  - **Property 35: CSV import-export round-trip**
  - **Validates: Requirements 8.1, 8.3**

- [ ] 11.2 Write property test for CSV import error reporting
  - **Property 36: CSV import error reporting**
  - **Validates: Requirements 8.2**

- [ ] 11.3 Write property test for JSON export completeness
  - **Property 37: JSON export completeness**
  - **Validates: Requirements 8.4**

- [ ] 11.4 Write property test for export filter application
  - **Property 38: Export filter application**
  - **Validates: Requirements 8.5**

- [ ] 12. Implement backup and restore functionality
  - Create backup function to copy database with timestamp
  - Create restore function with validation
  - Implement backup file format validation
  - Handle restore with data reload
  - _Requirements: 9.1-9.5_

- [ ] 12.1 Write property test for backup file validity
  - **Property 39: Backup file validity**
  - **Validates: Requirements 9.1**

- [ ] 12.2 Write property test for backup validation
  - **Property 40: Backup validation**
  - **Validates: Requirements 9.2**

- [ ] 12.3 Write property test for backup filename timestamp
  - **Property 41: Backup filename timestamp**

  - **Validates: Requirements 9.4**


- [ ] 12.4 Write property test for restore data consistency
  - **Property 42: Restore data consistency**
  - **Validates: Requirements 9.5**




- [ ] 13. Create currency and formatting utilities
  - Implement currency formatter with configurable currency
  - Implement date formatting helpers
  - Create number formatting utilities
  - _Requirements: 7.5, 10.1_

- [ ] 13.1 Write property test for currency formatting consistency
  - **Property 34: Currency formatting consistency**
  - **Validates: Requirements 7.5**


- [ ] 13.2 Write property test for currency setting application
  - **Property 44: Currency setting application**
  - **Validates: Requirements 10.1**

- [ ] 14. Implement chart generation utilities
  - Create pie chart generator using Matplotlib
  - Create line chart generator for trends
  - Create bar chart generator for comparisons
  - Integrate charts with PySide6 widgets
  - _Requirements: 7.2, 7.3_

- [ ] 15. Create main window GUI
  - Design and implement main window layout with PySide6
  - Add menu bar with File, Edit, View, Reports, Help menus
  - Create toolbar with quick action buttons
  - Add status bar for notifications
  - Implement application initialization and shutdown
  - _Requirements: All_

- [ ] 16. Create transaction form dialog
  - Design add/edit transaction form with all fields
  - Implement date picker widget
  - Add category dropdown populated from database
  - Add payment method dropdown
  - Implement tags input field
  - Add notes text area
  - Wire up save and cancel buttons
  - Integrate with TransactionManager for validation and persistence
  - _Requirements: 1.1-1.5, 2.1-2.2, 11.1-11.5_

- [ ] 16.1 Write property test for edit form pre-population
  - **Property 6: Edit form pre-population**
  - **Validates: Requirements 2.1**

- [ ] 17. Create transaction list view
  - Design transaction list with columns for date, amount, category, payment method
  - Implement column sorting with ascending/descending toggle
  - Add row selection with highlighting
  - Enable edit and delete buttons on selection
  - Implement pagination for large datasets (100 records per page)
  - Integrate with filter panel
  - _Requirements: 1.5, 6.1-6.5, 12.1-12.5_

- [ ] 17.1 Write property test for transaction list consistency
  - **Property 5: Transaction list consistency**
  - **Validates: Requirements 1.5**

- [ ] 17.2 Write property test for transaction list field completeness
  - **Property 50: Transaction list field completeness**
  - **Validates: Requirements 12.1**

- [ ] 17.3 Write property test for column sort correctness
  - **Property 51: Column sort correctness**
  - **Validates: Requirements 12.2, 12.3**

- [ ] 17.4 Write property test for transaction selection enables actions
  - **Property 52: Transaction selection enables actions**
  - **Validates: Requirements 12.5**

- [ ] 18. Create filter panel
  - Design filter panel with date range pickers
  - Add category multi-select filter
  - Add tag input filter
  - Add amount range filter (min/max)
  - Add "Apply Filters" and "Clear Filters" buttons
  - Wire filters to transaction list refresh
  - _Requirements: 6.1-6.5_

- [ ] 19. Create category manager dialog
  - Design category management window
  - Display categories grouped by type (income/expense)
  - Add create category form
  - Add edit and delete buttons
  - Handle referential integrity warnings for deletion
  - _Requirements: 3.1-3.5_

- [ ] 20. Create budget management dialog
  - Design budget dialog with category selection
  - Add amount input and period selection
  - Display current budget status with progress bars
  - Show spent, remaining, and percentage for each budget
  - Implement budget alert display
  - _Requirements: 5.1-5.5_

- [ ] 21. Create recurring transaction dialog
  - Design recurring rule form
  - Add frequency dropdown (daily, weekly, monthly, yearly)
  - Add template transaction fields
  - Display list of active recurring rules
  - Add edit and delete options
  - Show next occurrence date for each rule
  - _Requirements: 4.1-4.5_

- [ ] 22. Create reports window
  - Design reports window with date range selector
  - Add report type tabs (Summary, Category Breakdown, Trends)
  - Implement monthly summary display
  - Integrate pie chart for category breakdown
  - Integrate line chart for trend analysis
  - Add export report button
  - _Requirements: 7.1-7.4_

- [ ] 23. Create settings dialog
  - Design settings dialog with tabs for different setting categories
  - Add currency selection dropdown
  - Add theme selection (light/dark)
  - Add date format preference
  - Add backup location selector
  - Implement "Reset to Defaults" button
  - Wire settings to SettingsRepository
  - _Requirements: 10.1-10.5_

- [ ] 23.1 Write property test for settings reset to defaults
  - **Property 45: Settings reset to defaults**
  - **Validates: Requirements 10.5**

- [ ] 24. Implement theme support
  - Create light theme stylesheet
  - Create dark theme stylesheet
  - Implement theme switching logic
  - Apply theme to all windows and dialogs
  - Persist theme preference
  - _Requirements: 10.2_

- [ ] 25. Implement import/export UI
  - Add "Import CSV" menu item with file dialog
  - Add "Export CSV" menu item with file dialog
  - Add "Export JSON" menu item with file dialog
  - Display import progress and error messages
  - Show import summary (success/failure counts)
  - _Requirements: 8.1-8.5_

- [ ] 26. Implement backup/restore UI
  - Add "Backup Database" menu item with file dialog
  - Add "Restore Database" menu item with file dialog
  - Show confirmation dialog for restore with warning
  - Display backup/restore progress
  - Reload UI after successful restore
  - _Requirements: 9.1-9.5_

- [ ] 27. Implement recurring transaction processing
  - Add recurring transaction check on application startup
  - Process all due recurring transactions
  - Update next_date for processed rules
  - Display notification of created transactions
  - _Requirements: 4.2_

- [ ] 28. Implement budget alerts
  - Check budgets after each transaction add/edit
  - Display alert dialog when budget exceeded
  - Show visual indicators in budget view for exceeded budgets
  - _Requirements: 5.3_

- [ ] 29. Add confirmation dialogs
  - Implement delete confirmation for transactions
  - Implement delete confirmation for categories with transactions
  - Implement delete confirmation for budgets
  - Implement delete confirmation for recurring rules
  - Implement restore confirmation with data loss warning
  - _Requirements: 2.3, 9.3_

- [ ] 30. Implement error handling and user feedback
  - Add error message dialogs for all error conditions
  - Add success notifications for operations
  - Implement validation error highlighting in forms
  - Add tooltips for all form fields
  - Display loading indicators for long operations
  - _Requirements: 11.1-11.3_

- [ ] 31. Create default data initialization
  - Create default categories on first run (Uncategorized Income, Uncategorized Expense)
  - Initialize default settings (USD currency, light theme)
  - Create sample transactions (optional, for demo)
  - _Requirements: 3.1, 10.1, 10.2_

- [ ] 32. Checkpoint - Ensure all tests pass
  - Ensure all tests pass, ask the user if questions arise.

- [ ] 33. Implement application packaging
  - Create PyInstaller spec file
  - Configure build for Windows executable
  - Test packaged application
  - Create installer (optional)
  - _Requirements: All_

- [ ] 34. Create documentation
  - Write README with installation instructions
  - Document all features with screenshots
  - Create user guide for common workflows
  - Add troubleshooting section
  - Document data storage location
  - _Requirements: All_

- [ ] 35. Final testing and polish
  - Test all workflows end-to-end
  - Fix any remaining bugs
  - Optimize performance for large datasets
  - Polish UI/UX details
  - _Requirements: All_
