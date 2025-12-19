"""
Main window for Personal Expense Tracker.

Provides the primary user interface with transaction list, filters, and menus.
"""

from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
    QTableWidget, QTableWidgetItem, QLabel, QStatusBar, QMenuBar,
    QMenu, QToolBar, QMessageBox, QHeaderView, QFrame, QGridLayout,
    QScrollArea, QSizePolicy
)
from PySide6.QtCore import Qt, Signal, QSize
from PySide6.QtGui import QAction, QIcon, QFont, QPalette, QColor
from datetime import date
from decimal import Decimal


class MainWindow(QMainWindow):
    """Main application window."""
    
    def __init__(self, db_manager):
        super().__init__()
        self.db_manager = db_manager
        self.session = db_manager.get_session()
        
        self.setWindowTitle("Personal Expense Tracker")
        self.setGeometry(100, 100, 1400, 800)
        
        self._apply_modern_style()
        self._setup_ui()
        self._create_menus()
        self._load_transactions()
    
    def _apply_modern_style(self):
        """Apply sophisticated dark theme with brightened Noguchi Design purple palette."""
        self.setStyleSheet("""
            QMainWindow {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #2a2d3d, stop:1 #363a4f);
            }
            QWidget {
                background-color: transparent;
                color: #e0e1eb;
                font-family: 'Inter', 'SF Pro Display', 'Segoe UI', system-ui, sans-serif;
                font-size: 13px;
            }
            QLabel {
                color: #e0e1eb;
            }
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #3f4152, stop:1 #35374a);
                color: #e0e1eb;
                border: 1px solid rgba(224, 225, 235, 0.15);
                border-radius: 10px;
                padding: 11px 22px;
                font-size: 13px;
                font-weight: 600;
                letter-spacing: 0.3px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #4d4f62, stop:1 #3f4152);
                border: 1px solid rgba(126, 110, 180, 0.6);
            }
            QPushButton:pressed {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #35374a, stop:1 #2a2d3d);
            }
            QPushButton:disabled {
                background: #2f3142;
                color: #6a6b78;
                border: 1px solid rgba(224, 225, 235, 0.08);
            }
            QTableWidget {
                background: rgba(63, 65, 82, 0.5);
                backdrop-filter: blur(10px);
                border: 1px solid rgba(224, 225, 235, 0.15);
                border-radius: 16px;
                gridline-color: rgba(224, 225, 235, 0.08);
                color: #e0e1eb;
                selection-background-color: rgba(126, 110, 180, 0.3);
            }
            QTableWidget::item {
                padding: 14px 12px;
                border-bottom: 1px solid rgba(224, 225, 235, 0.08);
            }
            QTableWidget::item:selected {
                background: rgba(126, 110, 180, 0.25);
                border-left: 3px solid #7e6eb4;
            }
            QTableWidget::item:hover {
                background: rgba(224, 225, 235, 0.08);
            }
            QHeaderView::section {
                background: rgba(63, 65, 82, 0.7);
                color: #a5a6b8;
                padding: 14px 12px;
                border: none;
                border-bottom: 2px solid rgba(126, 110, 180, 0.5);
                font-weight: 600;
                font-size: 11px;
                text-transform: uppercase;
                letter-spacing: 0.8px;
            }
            QMenuBar {
                background: rgba(63, 65, 82, 0.85);
                backdrop-filter: blur(20px);
                color: #e0e1eb;
                border-bottom: 1px solid rgba(224, 225, 235, 0.15);
                padding: 6px;
            }
            QMenuBar::item {
                padding: 8px 16px;
                border-radius: 6px;
            }
            QMenuBar::item:selected {
                background: rgba(126, 110, 180, 0.25);
            }
            QMenu {
                background: rgba(63, 65, 82, 0.95);
                backdrop-filter: blur(20px);
                color: #e0e1eb;
                border: 1px solid rgba(224, 225, 235, 0.2);
                border-radius: 10px;
                padding: 8px;
            }
            QMenu::item {
                padding: 10px 24px;
                border-radius: 6px;
            }
            QMenu::item:selected {
                background: rgba(126, 110, 180, 0.3);
            }
            QStatusBar {
                background: rgba(63, 65, 82, 0.7);
                backdrop-filter: blur(10px);
                color: #a5a6b8;
                border-top: 1px solid rgba(224, 225, 235, 0.15);
                font-size: 12px;
            }
            QFrame {
                border-radius: 16px;
            }
            QScrollBar:vertical {
                background: transparent;
                width: 10px;
                margin: 0px;
            }
            QScrollBar::handle:vertical {
                background: rgba(126, 110, 180, 0.5);
                border-radius: 5px;
                min-height: 30px;
            }
            QScrollBar::handle:vertical:hover {
                background: rgba(126, 110, 180, 0.7);
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)
    
    def _create_stat_card(self, title, value, gradient_colors, icon_text=""):
        """Create a premium stat card with glassmorphism effect."""
        card = QFrame()
        
        # Create gradient string
        gradient_start, gradient_end = gradient_colors
        
        card.setStyleSheet(f"""
            QFrame {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 {gradient_start}, stop:1 {gradient_end});
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 18px;
                padding: 24px;
            }}
            QFrame:hover {{
                border: 1px solid rgba(255, 255, 255, 0.2);
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 {gradient_start}, stop:1 {gradient_end});
            }}
        """)
        card.setMinimumHeight(140)
        
        layout = QVBoxLayout(card)
        layout.setSpacing(12)
        layout.setContentsMargins(0, 0, 0, 0)
        
        # Icon and trend indicator
        header_layout = QHBoxLayout()
        
        if icon_text:
            icon_label = QLabel(icon_text)
            icon_label.setStyleSheet(f"""
                background: rgba(126, 110, 180, 0.35);
                backdrop-filter: blur(10px);
                color: #ffffff;
                border-radius: 12px;
                padding: 10px;
                font-size: 20px;
                font-weight: 700;
            """)
            icon_label.setFixedSize(48, 48)
            icon_label.setAlignment(Qt.AlignCenter)
            header_layout.addWidget(icon_label)
        
        header_layout.addStretch()
        
        # Trend indicator (placeholder for future enhancement)
        trend_label = QLabel("●")
        trend_label.setStyleSheet("color: rgba(126, 110, 180, 0.5); font-size: 10px;")
        header_layout.addWidget(trend_label)
        
        layout.addLayout(header_layout)
        
        layout.addSpacing(8)
        
        # Title
        title_label = QLabel(title)
        title_label.setStyleSheet("""
            color: rgba(224, 225, 235, 0.7);
            font-size: 11px;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 1px;
        """)
        layout.addWidget(title_label)
        
        # Value
        value_label = QLabel(value)
        value_label.setStyleSheet("""
            color: #e0e1eb;
            font-size: 32px;
            font-weight: 700;
            letter-spacing: -0.5px;
        """)
        layout.addWidget(value_label)
        
        layout.addStretch()
        
        return card, value_label
    
    def _setup_ui(self):
        """Set up the main user interface."""
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout with margins
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(20)
        
        # Header with enhanced typography
        header_layout = QHBoxLayout()
        
        # Title section
        title_container = QVBoxLayout()
        title_label = QLabel("Financial Dashboard")
        title_label.setStyleSheet("""
            font-size: 32px;
            font-weight: 700;
            color: #e0e1eb;
            letter-spacing: -0.5px;
        """)
        
        subtitle_label = QLabel("Track, analyze, and optimize your finances")
        subtitle_label.setStyleSheet("""
            font-size: 13px;
            color: rgba(224, 225, 235, 0.6);
            font-weight: 400;
            margin-top: 4px;
        """)
        
        title_container.addWidget(title_label)
        title_container.addWidget(subtitle_label)
        title_container.addStretch()
        
        header_layout.addLayout(title_container)
        header_layout.addStretch()
        
        # Quick action buttons with brightened purple gradient
        self.add_button = QPushButton("+ New Transaction")
        self.add_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #7e6eb4, stop:1 #9b8dd1);
                color: #ffffff;
                border: none;
                border-radius: 12px;
                padding: 14px 28px;
                font-size: 14px;
                font-weight: 700;
                letter-spacing: 0.3px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #8e7ec4, stop:1 #ab9dde);
            }
            QPushButton:pressed {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #6e5ea4, stop:1 #8b7dc1);
            }
        """)
        self.add_button.clicked.connect(self._on_add_transaction)
        header_layout.addWidget(self.add_button)
        
        main_layout.addLayout(header_layout)
        
        # Stats cards with brightened purple palette
        stats_layout = QGridLayout()
        stats_layout.setSpacing(20)
        
        # Income card - Bright purple gradient
        self.income_card, self.income_value_label = self._create_stat_card(
            "Total Income", "$0.00", 
            ("rgba(126, 110, 180, 0.3)", "rgba(126, 110, 180, 0.15)"),
            "↑"
        )
        
        # Expense card - Lighter gray gradient
        self.expense_card, self.expense_value_label = self._create_stat_card(
            "Total Expenses", "$0.00",
            ("rgba(63, 65, 82, 0.7)", "rgba(63, 65, 82, 0.5)"),
            "↓"
        )
        
        # Balance card - Vibrant purple gradient
        self.balance_card, self.balance_value_label = self._create_stat_card(
            "Net Balance", "$0.00",
            ("rgba(126, 110, 180, 0.35)", "rgba(126, 110, 180, 0.2)"),
            "="
        )
        
        # Count card - Bright light gradient
        self.count_card, self.count_value_label = self._create_stat_card(
            "Transactions", "0",
            ("rgba(224, 225, 235, 0.15)", "rgba(224, 225, 235, 0.08)"),
            "#"
        )
        
        stats_layout.addWidget(self.income_card, 0, 0)
        stats_layout.addWidget(self.expense_card, 0, 1)
        stats_layout.addWidget(self.balance_card, 0, 2)
        stats_layout.addWidget(self.count_card, 0, 3)
        
        main_layout.addLayout(stats_layout)
        
        # Recent transactions section with enhanced header
        transactions_header = QHBoxLayout()
        
        # Section title
        transactions_title_container = QVBoxLayout()
        transactions_title = QLabel("Recent Transactions")
        transactions_title.setStyleSheet("""
            font-size: 20px;
            font-weight: 700;
            color: #e0e1eb;
            letter-spacing: -0.3px;
        """)
        
        transactions_subtitle = QLabel("View and manage your financial activity")
        transactions_subtitle.setStyleSheet("""
            font-size: 12px;
            color: rgba(224, 225, 235, 0.6);
            font-weight: 400;
        """)
        
        transactions_title_container.addWidget(transactions_title)
        transactions_title_container.addWidget(transactions_subtitle)
        transactions_title_container.addStretch()
        
        transactions_header.addLayout(transactions_title_container)
        transactions_header.addStretch()
        
        # Action buttons with refined styling
        self.refresh_button = QPushButton("⟳ Refresh")
        self.edit_button = QPushButton("✎ Edit")
        self.delete_button = QPushButton("✕ Delete")
        
        for btn in [self.refresh_button, self.edit_button, self.delete_button]:
            btn.setStyleSheet("""
                QPushButton {
                    background: rgba(63, 65, 82, 0.7);
                    border: 1px solid rgba(224, 225, 235, 0.2);
                    border-radius: 8px;
                    padding: 10px 18px;
                    font-size: 13px;
                    font-weight: 600;
                }
                QPushButton:hover {
                    background: rgba(126, 110, 180, 0.4);
                    border: 1px solid rgba(126, 110, 180, 0.6);
                }
                QPushButton:disabled {
                    background: rgba(63, 65, 82, 0.4);
                    color: #6a6b78;
                }
            """)
        
        self.edit_button.clicked.connect(self._on_edit_transaction)
        self.delete_button.clicked.connect(self._on_delete_transaction)
        self.refresh_button.clicked.connect(self._load_transactions)
        
        self.edit_button.setEnabled(False)
        self.delete_button.setEnabled(False)
        
        transactions_header.addWidget(self.refresh_button)
        transactions_header.addWidget(self.edit_button)
        transactions_header.addWidget(self.delete_button)
        
        main_layout.addLayout(transactions_header)
        
        # Transaction table
        self.transaction_table = QTableWidget()
        self.transaction_table.setColumnCount(6)
        self.transaction_table.setHorizontalHeaderLabels([
            "Date", "Type", "Category", "Amount", "Payment", "Note"
        ])
        self.transaction_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.transaction_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.transaction_table.setSelectionMode(QTableWidget.SingleSelection)
        self.transaction_table.setAlternatingRowColors(True)
        self.transaction_table.itemSelectionChanged.connect(self._on_selection_changed)
        self.transaction_table.verticalHeader().setVisible(False)
        self.transaction_table.setShowGrid(False)
        
        main_layout.addWidget(self.transaction_table)
        
        # Status bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Ready")
    
    def _create_menus(self):
        """Create menu bar."""
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu("&File")
        
        import_action = QAction("&Import CSV...", self)
        import_action.triggered.connect(self._on_import_csv)
        file_menu.addAction(import_action)
        
        export_action = QAction("&Export CSV...", self)
        export_action.triggered.connect(self._on_export_csv)
        file_menu.addAction(export_action)
        
        file_menu.addSeparator()
        
        backup_action = QAction("&Backup Database...", self)
        backup_action.triggered.connect(self._on_backup)
        file_menu.addAction(backup_action)
        
        restore_action = QAction("&Restore Database...", self)
        restore_action.triggered.connect(self._on_restore)
        file_menu.addAction(restore_action)
        
        file_menu.addSeparator()
        
        exit_action = QAction("E&xit", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # Edit menu
        edit_menu = menubar.addMenu("&Edit")
        
        categories_action = QAction("Manage &Categories...", self)
        categories_action.triggered.connect(self._on_manage_categories)
        edit_menu.addAction(categories_action)
        
        budgets_action = QAction("Manage &Budgets...", self)
        budgets_action.triggered.connect(self._on_manage_budgets)
        edit_menu.addAction(budgets_action)
        
        recurring_action = QAction("Manage &Recurring Transactions...", self)
        recurring_action.triggered.connect(self._on_manage_recurring)
        edit_menu.addAction(recurring_action)
        
        edit_menu.addSeparator()
        
        settings_action = QAction("&Settings...", self)
        settings_action.triggered.connect(self._on_settings)
        edit_menu.addAction(settings_action)
        
        # View menu
        view_menu = menubar.addMenu("&View")
        
        refresh_action = QAction("&Refresh", self)
        refresh_action.triggered.connect(self._load_transactions)
        view_menu.addAction(refresh_action)
        
        # Reports menu
        reports_menu = menubar.addMenu("&Reports")
        
        reports_action = QAction("View &Reports...", self)
        reports_action.triggered.connect(self._on_view_reports)
        reports_menu.addAction(reports_action)
        
        # Help menu
        help_menu = menubar.addMenu("&Help")
        
        about_action = QAction("&About", self)
        about_action.triggered.connect(self._on_about)
        help_menu.addAction(about_action)
    

    def _load_transactions(self):
        """Load and display transactions."""
        from db.repository import TransactionRepository
        
        repo = TransactionRepository(self.session)
        transactions = repo.get_all(sort_by='date', order='desc', limit=100)
        
        self.transaction_table.setRowCount(len(transactions))
        
        total_income = Decimal('0')
        total_expense = Decimal('0')
        
        for row, transaction in enumerate(transactions):
            # Date
            date_item = QTableWidgetItem(str(transaction.date))
            date_item.setForeground(QColor("#a5a6b8"))
            self.transaction_table.setItem(row, 0, date_item)
            
            # Type with badge styling
            type_item = QTableWidgetItem(transaction.type.capitalize())
            if transaction.type == 'income':
                type_item.setForeground(QColor("#9b8dd1"))  # Bright purple for income
            else:
                type_item.setForeground(QColor("#7e6eb4"))  # Medium purple for expense
            self.transaction_table.setItem(row, 1, type_item)
            
            # Category
            category_item = QTableWidgetItem(transaction.category.name)
            category_item.setForeground(QColor("#e0e1eb"))
            self.transaction_table.setItem(row, 2, category_item)
            
            # Amount with color coding
            amount_str = f"${transaction.amount:,.2f}"
            amount_item = QTableWidgetItem(amount_str)
            amount_item.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
            if transaction.type == 'income':
                amount_item.setForeground(QColor("#9b8dd1"))  # Bright purple for income
            else:
                amount_item.setForeground(QColor("#7e6eb4"))  # Medium purple for expense
            amount_item.setFont(QFont("Segoe UI", 11, QFont.Bold))
            self.transaction_table.setItem(row, 3, amount_item)
            
            # Payment Method
            payment = transaction.payment_method or "-"
            payment_item = QTableWidgetItem(payment)
            payment_item.setForeground(QColor("#a5a6b8"))
            self.transaction_table.setItem(row, 4, payment_item)
            
            # Note
            note = transaction.note or "-"
            note_item = QTableWidgetItem(note[:40] + "..." if len(note) > 40 else note)
            note_item.setForeground(QColor("#7a7b88"))
            self.transaction_table.setItem(row, 5, note_item)
            
            # Store transaction ID
            self.transaction_table.item(row, 0).setData(Qt.UserRole, transaction.id)
            
            # Calculate totals
            if transaction.type == 'income':
                total_income += transaction.amount
            else:
                total_expense += transaction.amount
        
        # Update stat cards
        net_balance = total_income - total_expense
        self.income_value_label.setText(f"${total_income:,.2f}")
        self.expense_value_label.setText(f"${total_expense:,.2f}")
        self.balance_value_label.setText(f"${net_balance:,.2f}")
        self.count_value_label.setText(str(len(transactions)))
        
        # Update balance card color based on positive/negative
        if net_balance >= 0:
            self.balance_value_label.setStyleSheet("color: #9b8dd1; font-size: 32px; font-weight: 700; letter-spacing: -0.5px;")
        else:
            self.balance_value_label.setStyleSheet("color: #7e6eb4; font-size: 32px; font-weight: 700; letter-spacing: -0.5px;")
        
        self.status_bar.showMessage(f"Loaded {len(transactions)} transactions")
    
    def _on_selection_changed(self):
        """Handle transaction selection change."""
        has_selection = len(self.transaction_table.selectedItems()) > 0
        self.edit_button.setEnabled(has_selection)
        self.delete_button.setEnabled(has_selection)
    
    def _get_selected_transaction_id(self):
        """Get the ID of the currently selected transaction."""
        selected_rows = self.transaction_table.selectedItems()
        if selected_rows:
            row = self.transaction_table.currentRow()
            return self.transaction_table.item(row, 0).data(Qt.UserRole)
        return None
    
    def _on_add_transaction(self):
        """Handle add transaction button click."""
        from gui.transaction_form import TransactionFormDialog
        
        dialog = TransactionFormDialog(self.session, parent=self)
        if dialog.exec():
            self._load_transactions()
    
    def _on_edit_transaction(self):
        """Handle edit transaction button click."""
        transaction_id = self._get_selected_transaction_id()
        if transaction_id:
            from gui.transaction_form import TransactionFormDialog
            
            dialog = TransactionFormDialog(self.session, transaction_id=transaction_id, parent=self)
            if dialog.exec():
                self._load_transactions()
    
    def _on_delete_transaction(self):
        """Handle delete transaction button click."""
        transaction_id = self._get_selected_transaction_id()
        if transaction_id:
            reply = QMessageBox.question(
                self, "Confirm Delete",
                "Are you sure you want to delete this transaction?",
                QMessageBox.Yes | QMessageBox.No
            )
            
            if reply == QMessageBox.Yes:
                from db.repository import TransactionRepository
                repo = TransactionRepository(self.session)
                if repo.delete(transaction_id):
                    self._load_transactions()
                    self.status_bar.showMessage("Transaction deleted successfully")
                else:
                    QMessageBox.warning(self, "Error", "Failed to delete transaction")
    
    def _on_import_csv(self):
        """Handle import CSV action."""
        QMessageBox.information(self, "Import CSV", "Import functionality will be implemented later.")
    
    def _on_export_csv(self):
        """Handle export CSV action."""
        QMessageBox.information(self, "Export CSV", "Export functionality will be implemented later.")
    
    def _on_backup(self):
        """Handle backup action."""
        QMessageBox.information(self, "Backup", "Backup functionality will be implemented later.")
    
    def _on_restore(self):
        """Handle restore action."""
        QMessageBox.information(self, "Restore", "Restore functionality will be implemented later.")
    
    def _on_manage_categories(self):
        """Handle manage categories action."""
        QMessageBox.information(self, "Manage Categories", "Category management will be implemented later.")
    
    def _on_manage_budgets(self):
        """Handle manage budgets action."""
        QMessageBox.information(self, "Manage Budgets", "Budget management will be implemented later.")
    
    def _on_manage_recurring(self):
        """Handle manage recurring transactions action."""
        QMessageBox.information(self, "Manage Recurring", "Recurring transaction management will be implemented later.")
    
    def _on_settings(self):
        """Handle settings action."""
        QMessageBox.information(self, "Settings", "Settings dialog will be implemented later.")
    
    def _on_view_reports(self):
        """Handle view reports action."""
        QMessageBox.information(self, "Reports", "Reports window will be implemented later.")
    
    def _on_about(self):
        """Handle about action."""
        QMessageBox.about(
            self, "About Personal Expense Tracker",
            "<h3>Personal Expense Tracker v1.0</h3>"
            "<p>A comprehensive desktop application for managing personal finances.</p>"
            "<p>Built with Python and PySide6</p>"
        )
    
    def closeEvent(self, event):
        """Handle window close event."""
        self.session.close()
        event.accept()
