
DARK_THEME = """
QWidget {
    background-color: #1e1e2e;
    color: #cdd6f4;
    font-family: 'Segoe UI', 'Roboto', sans-serif;
    font-size: 14px;
}

QScrollArea {
    background-color: transparent;
    border: none;
}

QScrollArea > QWidget > QWidget {
    background-color: transparent;
}

/* Account Card Styles */
QFrame#AccountCard {
    background-color: #313244;
    border-radius: 12px;
    border: 1px solid #45475a;
}

QFrame#AccountCard:hover {
    background-color: #45475a;
    border: 1px solid #585b70;
}

QLabel#ServiceName {
    font-size: 18px;
    font-weight: bold;
    color: #89b4fa;
    margin-bottom: 4px;
}

QLabel#AccountDetail {
    color: #a6adc8;
    font-size: 12px;
}

/* Buttons */
QPushButton {
    background-color: #89b4fa;
    color: #1e1e2e;
    border-radius: 6px;
    padding: 8px 16px;
    font-weight: bold;
    border: none;
}

QPushButton:hover {
    background-color: #b4befe;
}

QPushButton:pressed {
    background-color: #74c7ec;
}

/* Secondary Button (Cancel, etc) */
QPushButton#SecondaryButton {
    background-color: #45475a;
    color: #cdd6f4;
}

QPushButton#SecondaryButton:hover {
    background-color: #585b70;
}

/* Line Edit */
QLineEdit {
    background-color: #181825;
    border: 1px solid #313244;
    border-radius: 4px;
    padding: 6px;
    color: #cdd6f4;
}

QLineEdit:focus {
    border: 1px solid #89b4fa;
}

/* Table View */
QTableView {
    background-color: #181825;
    gridline-color: #313244;
    color: #cdd6f4;
    border: none;
}

QHeaderView::section {
    background-color: #313244;
    color: #cdd6f4;
    padding: 6px;
    border: none;
}
"""

LIGHT_THEME = """
QWidget {
    background-color: #eff1f5;
    color: #4c4f69;
    font-family: 'Segoe UI', 'Roboto', sans-serif;
    font-size: 14px;
}

QScrollArea {
    background-color: transparent;
    border: none;
}

QScrollArea > QWidget > QWidget {
    background-color: transparent;
}

/* Account Card Styles */
QFrame#AccountCard {
    background-color: #e6e9ef;
    border-radius: 12px;
    border: 1px solid #bcc0cc;
}

QFrame#AccountCard:hover {
    background-color: #dce0e8;
    border: 1px solid #acb0be;
}

QLabel#ServiceName {
    font-size: 18px;
    font-weight: bold;
    color: #1e66f5;
    margin-bottom: 4px;
}

QLabel#AccountDetail {
    color: #6c6f85;
    font-size: 12px;
}

/* Buttons */
QPushButton {
    background-color: #1e66f5;
    color: #eff1f5;
    border-radius: 6px;
    padding: 8px 16px;
    font-weight: bold;
    border: none;
}

QPushButton:hover {
    background-color: #7287fd;
}

QPushButton:pressed {
    background-color: #209fb5;
}

/* Secondary Button (Cancel, etc) */
QPushButton#SecondaryButton {
    background-color: #ccd0da;
    color: #4c4f69;
}

QPushButton#SecondaryButton:hover {
    background-color: #bcc0cc;
}

/* Line Edit */
QLineEdit {
    background-color: #ffffff;
    border: 1px solid #ccd0da;
    border-radius: 4px;
    padding: 6px;
    color: #4c4f69;
}

QLineEdit:focus {
    border: 1px solid #1e66f5;
}

/* Table View */
QTableView {
    background-color: #ffffff;
    gridline-color: #ccd0da;
    color: #4c4f69;
    border: none;
}

QHeaderView::section {
    background-color: #ccd0da;
    color: #4c4f69;
    padding: 6px;
    border: none;
}
"""
