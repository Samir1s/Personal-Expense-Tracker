# Personal Expense Tracker

A comprehensive desktop application for managing personal finances, built with Python and PySide6.

## Features

- **Transaction Management**: Add, edit, and delete income and expense transactions
- **Categorization**: Organize transactions with custom categories
- **Recurring Transactions**: Automate regular income and expenses
- **Budget Tracking**: Set monthly budgets with alerts when exceeded
- **Advanced Filtering**: Search transactions by date, category, tags, and amount
- **Reports & Charts**: Visualize spending patterns with interactive charts
- **Import/Export**: CSV and JSON support for data portability
- **Backup & Restore**: Protect your financial data
- **Customization**: Multiple themes and currency support

## Installation

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)

### Setup

1. Clone or download this repository
2. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:
   - Windows: `venv\Scripts\activate`
   - macOS/Linux: `source venv/bin/activate`

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the application:
```bash
python app.py
```

## Development Status

This application is currently under development. Features are being implemented according to the specification in `.kiro/specs/expense-tracker/`.

## Project Structure

```
expense-tracker/
├── app.py                 # Application entry point
├── requirements.txt       # Python dependencies
├── db/                    # Database models and repositories
├── business/              # Business logic layer
├── gui/                   # User interface components
├── utils/                 # Utility functions
└── tests/                 # Test suite
```

## Technology Stack

- **GUI**: PySide6 (Qt for Python)
- **Database**: SQLite with SQLAlchemy ORM
- **Charts**: Matplotlib
- **Testing**: pytest, Hypothesis (property-based testing)
- **Packaging**: PyInstaller

## License

This project is open source and available under the MIT License.

## Contributing

This is a personal project, but suggestions and feedback are welcome!
