"""
Transaction form dialog for adding and editing transactions.
"""

from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QFormLayout, QLabel,
    QPushButton, QLineEdit, QComboBox, QDateEdit, QTextEdit,
    QMessageBox
)
from PySide6.QtCore import Qt, QDate
from PySide6.QtGui import QFont
from datetime import date
from decimal import Decimal
from db.repository import CategoryRepository
from business.transaction_manager import TransactionManager


class TransactionFormDialog(QDialog):
    """Dialog for adding or editing a transaction."""
    
    def __init__(self, session, transaction_id=None, parent=None):
        super().__init__(parent)
        self.session = session
        self.transaction_id = transaction_id
        self.transaction_manager = TransactionManager(session)
        self.category_repo = CategoryRepository(session)
        
        self.setWindowTitle("Add Transaction" if transaction_id is None else "Edit Transaction")
        self.setModal(True)
        self.setMinimumWidth(500)
        
        self._apply_style()
        self._setup_ui()
        self._load_categories()
        
        if transaction_id:
            self._load_transaction()
    
    def _apply_style(self):
        """Apply brightened Noguchi Design purple palette to match main window."""
        self.setStyleSheet("""
            QDialog {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #2a2d3d, stop:1 #363a4f);
            }
            QLabel {
                color: #e0e1eb;
                font-size: 13px;
                font-weight: 500;
            }
            QLineEdit, QComboBox, QDateEdit, QTextEdit {
                background: rgba(63, 65, 82, 0.7);
                color: #e0e1eb;
                border: 1px solid rgba(224, 225, 235, 0.2);
                border-radius: 10px;
                padding: 12px;
                font-size: 13px;
                font-family: 'Inter', 'SF Pro Display', 'Segoe UI', system-ui, sans-serif;
            }
            QLineEdit:focus, QComboBox:focus, QDateEdit:focus, QTextEdit:focus {
                border: 1px solid rgba(126, 110, 180, 0.7);
                background: rgba(63, 65, 82, 0.9);
            }
            QComboBox::drop-down {
                border: none;
                width: 30px;
            }
            QComboBox::down-arrow {
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 6px solid rgba(224, 225, 235, 0.7);
                margin-right: 8px;
            }
            QComboBox QAbstractItemView {
                background: rgba(63, 65, 82, 0.95);
                color: #e0e1eb;
                border: 1px solid rgba(224, 225, 235, 0.2);
                border-radius: 8px;
                selection-background-color: rgba(126, 110, 180, 0.4);
                padding: 4px;
            }
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #7e6eb4, stop:1 #9b8dd1);
                color: #ffffff;
                border: none;
                border-radius: 10px;
                padding: 12px 28px;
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
            QPushButton#cancelButton {
                background: rgba(63, 65, 82, 0.7);
                border: 1px solid rgba(224, 225, 235, 0.2);
                color: #e0e1eb;
            }
            QPushButton#cancelButton:hover {
                background: rgba(63, 65, 82, 0.9);
                border: 1px solid rgba(224, 225, 235, 0.3);
            }
        """)
    
    def _setup_ui(self):
        """Set up the dialog UI."""
        layout = QVBoxLayout(self)
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # Title with brightened palette
        title = QLabel("Add New Transaction" if self.transaction_id is None else "Edit Transaction")
        title.setStyleSheet("""
            font-size: 24px;
            font-weight: 700;
            color: #e0e1eb;
            letter-spacing: -0.5px;
            margin-bottom: 8px;
        """)
        layout.addWidget(title)
        
        # Subtitle
        subtitle = QLabel("Fill in the details below to record your transaction")
        subtitle.setStyleSheet("""
            font-size: 13px;
            color: rgba(224, 225, 235, 0.6);
            margin-bottom: 12px;
        """)
        layout.addWidget(subtitle)
        
        # Form
        form_layout = QFormLayout()
        form_layout.setSpacing(15)
        form_layout.setLabelAlignment(Qt.AlignRight)
        
        # Date
        self.date_edit = QDateEdit()
        self.date_edit.setDate(QDate.currentDate())
        self.date_edit.setCalendarPopup(True)
        self.date_edit.setDisplayFormat("yyyy-MM-dd")
        form_layout.addRow("Date:", self.date_edit)
        
        # Type
        self.type_combo = QComboBox()
        self.type_combo.addItems(["Expense", "Income"])
        self.type_combo.currentTextChanged.connect(self._on_type_changed)
        form_layout.addRow("Type:", self.type_combo)
        
        # Amount
        self.amount_edit = QLineEdit()
        self.amount_edit.setPlaceholderText("0.00")
        form_layout.addRow("Amount:", self.amount_edit)
        
        # Category
        self.category_combo = QComboBox()
        form_layout.addRow("Category:", self.category_combo)
        
        # Payment Method
        self.payment_combo = QComboBox()
        self.payment_combo.setEditable(True)
        self.payment_combo.addItems(["Cash", "Credit Card", "Debit Card", "Bank Transfer", "Other"])
        form_layout.addRow("Payment Method:", self.payment_combo)
        
        # Tags
        self.tags_edit = QLineEdit()
        self.tags_edit.setPlaceholderText("Comma-separated tags (optional)")
        form_layout.addRow("Tags:", self.tags_edit)
        
        # Note
        self.note_edit = QTextEdit()
        self.note_edit.setPlaceholderText("Additional notes (optional)")
        self.note_edit.setMaximumHeight(100)
        form_layout.addRow("Note:", self.note_edit)
        
        layout.addLayout(form_layout)
        
        # Buttons
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        
        self.cancel_button = QPushButton("Cancel")
        self.cancel_button.setObjectName("cancelButton")
        self.cancel_button.clicked.connect(self.reject)
        button_layout.addWidget(self.cancel_button)
        
        self.save_button = QPushButton("Save Transaction")
        self.save_button.clicked.connect(self._on_save)
        button_layout.addWidget(self.save_button)
        
        layout.addLayout(button_layout)
    
    def _load_categories(self):
        """Load categories into the combo box."""
        self.category_combo.clear()
        
        # Get current type
        trans_type = 'expense' if self.type_combo.currentText() == "Expense" else 'income'
        
        # Load categories of matching type
        categories = self.category_repo.get_all(category_type=trans_type)
        
        for category in categories:
            self.category_combo.addItem(category.name, category.id)
    
    def _on_type_changed(self):
        """Handle transaction type change."""
        self._load_categories()
    
    def _load_transaction(self):
        """Load existing transaction data for editing."""
        transaction = self.transaction_manager.get_transaction(self.transaction_id)
        if transaction:
            # Set date
            self.date_edit.setDate(QDate(transaction.date.year, transaction.date.month, transaction.date.day))
            
            # Set type
            self.type_combo.setCurrentText("Income" if transaction.type == 'income' else "Expense")
            
            # Set amount
            self.amount_edit.setText(str(transaction.amount))
            
            # Set category
            for i in range(self.category_combo.count()):
                if self.category_combo.itemData(i) == transaction.category_id:
                    self.category_combo.setCurrentIndex(i)
                    break
            
            # Set payment method
            if transaction.payment_method:
                self.payment_combo.setCurrentText(transaction.payment_method)
            
            # Set tags
            if transaction.tags:
                self.tags_edit.setText(transaction.tags)
            
            # Set note
            if transaction.note:
                self.note_edit.setPlainText(transaction.note)
    
    def _on_save(self):
        """Handle save button click."""
        # Get form data
        trans_date = self.date_edit.date().toPython()
        trans_type = 'expense' if self.type_combo.currentText() == "Expense" else 'income'
        amount_text = self.amount_edit.text().strip()
        category_id = self.category_combo.currentData()
        payment_method = self.payment_combo.currentText().strip() or None
        tags = self.tags_edit.text().strip() or None
        note = self.note_edit.toPlainText().strip() or None
        
        # Validate
        if not amount_text:
            QMessageBox.warning(self, "Validation Error", "Please enter an amount.")
            return
        
        if category_id is None:
            QMessageBox.warning(self, "Validation Error", "Please select a category.")
            return
        
        try:
            amount = Decimal(amount_text)
        except:
            QMessageBox.warning(self, "Validation Error", "Please enter a valid amount.")
            return
        
        # Save transaction
        if self.transaction_id is None:
            # Create new transaction
            transaction, validation = self.transaction_manager.create_transaction(
                date_value=trans_date,
                amount=amount,
                trans_type=trans_type,
                category_id=category_id,
                payment_method=payment_method,
                tags=tags,
                note=note
            )
            
            if not validation.is_valid:
                QMessageBox.warning(self, "Validation Error", validation.error_message)
                return
            
            QMessageBox.information(self, "Success", "Transaction created successfully!")
        else:
            # Update existing transaction
            transaction, validation = self.transaction_manager.update_transaction(
                transaction_id=self.transaction_id,
                date=trans_date,
                amount=amount,
                type=trans_type,
                category_id=category_id,
                payment_method=payment_method,
                tags=tags,
                note=note
            )
            
            if not validation.is_valid:
                QMessageBox.warning(self, "Validation Error", validation.error_message)
                return
            
            QMessageBox.information(self, "Success", "Transaction updated successfully!")
        
        self.accept()
