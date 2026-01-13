import sys
from PyQt6.QtWidgets import QApplication
from src.ui.main_window import MainWindow

def verify_theme():
    app = QApplication(sys.argv)
    window = MainWindow()
    
    # Check default (Dark)
    print("Initial Theme Combo Text:", window.theme_combo.currentText())
    assert window.theme_combo.currentText() == "Dark"
    
    # Detect if style sheet is applied. 
    # NOTE: verify_theme creates its own QApplication without setting initial stylesheet.
    # We must trigger it or set it.
    window.switch_theme("Dark")
    assert len(app.styleSheet()) > 0
    print("Default Dark theme verification passed.")
    
    # Switch to Light
    window.switch_theme("Light")
    # In headless, we can only verify app stylesheet changes, not visuals
    # LIGHT_THEME content should act indexable
    assert "eff1f5" in app.styleSheet() # Check for specific light hex code
    print("Switch to Light theme verification passed.")
    
    # Switch to System
    window.switch_theme("System")
    assert app.styleSheet() == ""
    print("Switch to System theme verification passed.")

if __name__ == "__main__":
    verify_theme()
