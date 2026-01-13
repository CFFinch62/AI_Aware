from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QScrollArea, 
                             QGridLayout, QPushButton, QHBoxLayout, QLabel, QInputDialog, QComboBox, QApplication)
from PyQt6.QtCore import Qt, QSettings
from src.data_manager import DataManager
from src.ui.widgets import AccountCard
from src.ui.detail_dialog import DetailDialog
from src.models import Account
from src.ui.styles import DARK_THEME, LIGHT_THEME

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AI Aware")
        self.resize(1000, 700)
        self.data_manager = DataManager()
        self.settings = QSettings("AIAware", "App")
        self.setup_ui()

    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        
        # Header
        header_layout = QHBoxLayout()
        title_label = QLabel("My AI Accounts")
        title_label.setStyleSheet("font-size: 24px; font-weight: bold; color: #89b4fa;")
        header_layout.addWidget(title_label)
        
        header_layout.addStretch()

        # Theme Selector
        self.theme_combo = QComboBox()
        self.theme_combo.addItems(["Dark", "Light", "System"])
        
        # Restore saved theme
        saved_theme = self.settings.value("theme", "Dark")
        self.theme_combo.setCurrentText(saved_theme)
        
        # Connect signal AFTER setting initial value to avoid double trigger during setup
        # or relying on setCurrentText triggering it to apply theme. 
        # Actually letting it trigger is good to apply style on startup.
        self.theme_combo.currentTextChanged.connect(self.switch_theme)
        
        # Ensure style is applied at startup (if signal didn't fire because default was same as first item)
        self.switch_theme(saved_theme)
        
        header_layout.addWidget(self.theme_combo)
        
        add_btn = QPushButton("+ Add Account")
        add_btn.clicked.connect(self.add_account)
        header_layout.addWidget(add_btn)
        
        main_layout.addLayout(header_layout)
        
        # Scroll Area for Cards
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        self.container = QWidget()
        self.grid_layout = QGridLayout(self.container)
        self.grid_layout.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
        # self.grid_layout.setSpacing(15)
        
        scroll.setWidget(self.container)
        main_layout.addWidget(scroll)
        
        self.refresh_grid()

    def refresh_grid(self):
        # Clear existing
        for i in reversed(range(self.grid_layout.count())): 
            self.grid_layout.itemAt(i).widget().setParent(None)

        accounts = self.data_manager.get_all_accounts()
        
        # 3 columns
        cols = 3
        for i, account in enumerate(accounts):
            card = AccountCard(account)
            card.clicked.connect(self.open_detail)
            row = i // cols
            col = i % cols
            self.grid_layout.addWidget(card, row, col)

    def open_detail(self, account_id):
        account = self.data_manager.get_account_by_id(account_id)
        if account:
            dialog = DetailDialog(account, self.data_manager, self)
            dialog.exec()
            self.refresh_grid() # Refresh in case of edits/deletes

    def add_account(self):
        # Create a blank account and open detail dialog
        # Or ask for name first. Let's create blank and edit.
        new_account = Account(service_name="New Service")
        self.data_manager.add_account(new_account)
        
        # Open details to fill in
        # Open details to fill in
        self.open_detail(new_account.id)

    def switch_theme(self, theme_name):
        app = QApplication.instance()
        if theme_name == "Dark":
            app.setStyleSheet(DARK_THEME)
            # Update title color style if needed
        elif theme_name == "Light":
            app.setStyleSheet(LIGHT_THEME)
        else:
            app.setStyleSheet("") # System default
            
        # Save preference
        self.settings.setValue("theme", theme_name)
