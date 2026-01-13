from PyQt6.QtWidgets import QFrame, QVBoxLayout, QLabel, QPushButton, QHBoxLayout
from PyQt6.QtCore import Qt, pyqtSignal
from src.models import Account

class AccountCard(QFrame):
    clicked = pyqtSignal(str) # Emits account ID

    def __init__(self, account: Account, parent=None):
        super().__init__(parent)
        self.account = account
        self.setObjectName("AccountCard")
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(4)
        
        # Header (Service Name)
        name_label = QLabel(self.account.service_name)
        name_label.setObjectName("ServiceName")
        layout.addWidget(name_label)
        
        # Details
        username_label = QLabel(f"User: {self.account.username}")
        username_label.setObjectName("AccountDetail")
        layout.addWidget(username_label)
        
        plan_label = QLabel(f"Plan: {self.account.plan}")
        plan_label.setObjectName("AccountDetail")
        layout.addWidget(plan_label)
        
        price_label = QLabel(f"Price: {self.account.price}")
        price_label.setObjectName("AccountDetail")
        layout.addWidget(price_label)
        
        layout.addStretch()

    def mousePressEvent(self, event):
        self.clicked.emit(self.account.id)
        super().mousePressEvent(event)
