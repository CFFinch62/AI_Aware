from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, 
                             QPushButton, QTabWidget, QWidget, QTableWidget, QTableWidgetItem, 
                             QHeaderView, QMessageBox, QFormLayout)
from PyQt6 import QtCore
from src.models import Account, UsageLog
from src.data_manager import DataManager
from src.integrations import FetcherFactory
from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, 
                             QPushButton, QTabWidget, QWidget, QTableWidget, QTableWidgetItem, 
                             QHeaderView, QMessageBox, QFormLayout, QComboBox)

class DetailDialog(QDialog):
    def __init__(self, account: Account, data_manager: DataManager, parent=None):
        super().__init__(parent)
        self.account = account
        self.data_manager = data_manager
        self.setWindowTitle(f"Details: {account.service_name}")
        self.resize(600, 500)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        self.tabs = QTabWidget()
        layout.addWidget(self.tabs)
        
        # Tab 1: Info
        self.info_tab = QWidget()
        self.setup_info_tab()
        self.tabs.addTab(self.info_tab, "General Info")
        
        # Tab 2: Usage
        self.usage_tab = QWidget()
        self.setup_usage_tab()
        self.usage_tab = QWidget()
        self.setup_usage_tab()
        self.tabs.addTab(self.usage_tab, "Usage Logs")
        
        # Tab 3: Integrations
        self.integration_tab = QWidget()
        self.setup_integration_tab()
        self.tabs.addTab(self.integration_tab, "Integrations")
        
        # Bottom Buttons
        btn_layout = QHBoxLayout()
        btn_layout.addStretch()
        
        self.save_btn = QPushButton("Save Changes")
        self.save_btn.clicked.connect(self.save_account)
        btn_layout.addWidget(self.save_btn)
        
        self.close_btn = QPushButton("Close")
        self.close_btn.setObjectName("SecondaryButton")
        self.close_btn.clicked.connect(self.accept)
        btn_layout.addWidget(self.close_btn)
        
        layout.addLayout(btn_layout)

    def setup_info_tab(self):
        layout = QFormLayout(self.info_tab)
        
        self.name_edit = QLineEdit(self.account.service_name)
        layout.addRow("Service Name:", self.name_edit)
        
        self.username_edit = QLineEdit(self.account.username)
        layout.addRow("Username:", self.username_edit)
        
        self.password_edit = QLineEdit(self.account.password)
        self.password_edit.setEchoMode(QLineEdit.EchoMode.Password)
        
        pwd_layout = QHBoxLayout()
        pwd_layout.addWidget(self.password_edit)
        self.toggle_pwd_btn = QPushButton("Show")
        self.toggle_pwd_btn.setCheckable(True)
        self.toggle_pwd_btn.clicked.connect(self.toggle_password)
        self.toggle_pwd_btn.setFixedWidth(60)
        pwd_layout.addWidget(self.toggle_pwd_btn)
        
        layout.addRow("Password:", pwd_layout)
        
        self.plan_edit = QLineEdit(self.account.plan)
        layout.addRow("Plan:", self.plan_edit)
        
        self.price_edit = QLineEdit(self.account.price)
        layout.addRow("Price:", self.price_edit)

        # Delete Button
        self.delete_btn = QPushButton("Delete Account")
        self.delete_btn.setStyleSheet("background-color: #f38ba8; color: #1e1e2e;") # Red
        self.delete_btn.clicked.connect(self.delete_account)
        layout.addRow("", self.delete_btn)

    def toggle_password(self):
        if self.toggle_pwd_btn.isChecked():
            self.password_edit.setEchoMode(QLineEdit.EchoMode.Normal)
            self.toggle_pwd_btn.setText("Hide")
        else:
            self.password_edit.setEchoMode(QLineEdit.EchoMode.Password)
            self.toggle_pwd_btn.setText("Show")

    def save_account(self):
        self.account.service_name = self.name_edit.text()
        self.account.username = self.username_edit.text()
        self.account.password = self.password_edit.text()
        self.account.plan = self.plan_edit.text()
        self.account.plan = self.plan_edit.text()
        self.account.price = self.price_edit.text()
        self.save_integrations()
        
        if self.data_manager.update_account(self.account):
            QMessageBox.information(self, "Success", "Account updated successfully.")
        else:
            QMessageBox.warning(self, "Error", "Failed to update account.")

    def delete_account(self):
        confirm = QMessageBox.question(self, "Confirm Delete", 
                                       f"Are you sure you want to delete {self.account.service_name}?",
                                       QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if confirm == QMessageBox.StandardButton.Yes:
            self.data_manager.delete_account(self.account.id)
            self.accept()

    def setup_usage_tab(self):
        layout = QVBoxLayout(self.usage_tab)
        
        self.usage_table = QTableWidget()
        self.usage_table.setColumnCount(4)
        self.usage_table.setHorizontalHeaderLabels(["Date", "Project", "Metric", "Notes"])
        self.usage_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        layout.addWidget(self.usage_table)
        
        self.refresh_usage_table()
        
        add_btn = QPushButton("Add Usage Log")
        add_btn.clicked.connect(self.add_usage_log)
        layout.addWidget(add_btn)

    def refresh_usage_table(self):
        self.usage_table.setRowCount(len(self.account.usage_logs))
        for row, log in enumerate(reversed(self.account.usage_logs)): # Show newest first
            self.usage_table.setItem(row, 0, QTableWidgetItem(log.date))
            self.usage_table.setItem(row, 1, QTableWidgetItem(log.project))
            self.usage_table.setItem(row, 2, QTableWidgetItem(f"{log.amount} {log.metric}"))
            self.usage_table.setItem(row, 3, QTableWidgetItem(log.notes))

    def add_usage_log(self):
        # Simple input dialog for now, can be improved
        # For speed, let's just make a mini dialog
        dialog = QDialog(self)
        dialog.setWindowTitle("Add Usage Log")
        layout = QFormLayout(dialog)
        
        project = QLineEdit()
        layout.addRow("Project:", project)
        
        amount = QLineEdit()
        layout.addRow("Amount:", amount)
        
        metric = QLineEdit()
        layout.addRow("Metric (e.g. Tokens):", metric)
        
        notes = QLineEdit()
        layout.addRow("Notes:", notes)
        
        btn = QPushButton("Add")
        btn.clicked.connect(dialog.accept)
        layout.addRow(btn)
        
        if dialog.exec():
            log = UsageLog(
                project=project.text(),
                amount=amount.text(),
                metric=metric.text(),
                notes=notes.text()
            )
            self.data_manager.add_usage_log(self.account.id, log)
            # Log added to DB, but we need to update local account object to see it immediately
            # Actually data_manager.add_usage_log appends to 'account.usage_logs' reference if it's the same object
            # But let's check. get_account_by_id returns reference from list.
            # So refreshing table should work.
            self.refresh_usage_table()

    def setup_integration_tab(self):
        layout = QFormLayout(self.integration_tab)
        
        layout.addRow(QLabel("Configure automatic usage tracking if supported."))
        
        self.provider_combo = QComboBox()
        self.provider_combo.addItems(["None", "OpenAI", "Anthropic"])
        current_provider = self.account.api_config.get('provider', 'None')
        self.provider_combo.setCurrentText(current_provider)
        layout.addRow("Provider:", self.provider_combo)
        
        self.api_key_edit = QLineEdit(self.account.api_config.get('api_key', ''))
        self.api_key_edit.setEchoMode(QLineEdit.EchoMode.Password)
        layout.addRow("API Key:", self.api_key_edit)
        
        self.org_id_edit = QLineEdit(self.account.api_config.get('org_id', ''))
        layout.addRow("Org ID (Optional):", self.org_id_edit)
        
        btn_layout = QHBoxLayout()
        test_btn = QPushButton("Test Connection")
        test_btn.clicked.connect(self.test_connection)
        btn_layout.addWidget(test_btn)
        
        sync_btn = QPushButton("Sync Usage Now")
        sync_btn.clicked.connect(self.sync_usage)
        btn_layout.addWidget(sync_btn)
        
        layout.addRow(btn_layout)

    def save_integrations(self):
        # Called by save_account
        self.account.api_config['provider'] = self.provider_combo.currentText()
        self.account.api_config['api_key'] = self.api_key_edit.text()
        self.account.api_config['org_id'] = self.org_id_edit.text()

    def test_connection(self):
        provider = self.provider_combo.currentText()
        api_key = self.api_key_edit.text()
        
        if provider == "None" or not api_key:
            QMessageBox.warning(self, "Warning", "Please select a provider and enter an API Key.")
            return

        fetcher = FetcherFactory.get_fetcher(provider)
        if fetcher:
            if fetcher.test_connection(api_key):
                QMessageBox.information(self, "Success", f"Connected to {provider} successfully!")
            else:
                QMessageBox.critical(self, "Failed", f"Could not connect to {provider}. Check your key.")
        else:
            QMessageBox.warning(self, "Error", "Provider not implemented yet.")

    def sync_usage(self):
        provider = self.provider_combo.currentText()
        api_key = self.api_key_edit.text()
        org_id = self.org_id_edit.text()
        
        if provider == "None" or not api_key:
            QMessageBox.warning(self, "Warning", "Please configure integration first.")
            return

        fetcher = FetcherFactory.get_fetcher(provider)
        if fetcher:
            result = fetcher.fetch_usage(api_key, org_id)
            if 'error' in result:
                QMessageBox.critical(self, "Sync Failed", f"Error: {result['error']}")
            else:
                # Add usage log automatically
                log = UsageLog(
                    project="API Snyc",
                    metric=result.get('metric', 'USD'),
                    amount=result.get('amount', '0'),
                    notes=f"Auto-sync: {result.get('details', '')}"
                )
                self.data_manager.add_usage_log(self.account.id, log)
                self.refresh_usage_table()
                QMessageBox.information(self, "Synced", f"Added usage log: {log.amount} {log.metric}")
