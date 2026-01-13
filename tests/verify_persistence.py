import sys
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import QSettings
from src.ui.main_window import MainWindow

def verify_theme_persistence():
    app = QApplication(sys.argv)
    
    # 1. Clear any existing settings to start fresh
    settings = QSettings("AIAware", "App")
    settings.clear()
    
    # 2. Launch MainWindow
    window1 = MainWindow()
    # Apply Light Theme
    window1.switch_theme("Light")
    # Verify it changed (logic from previous test)
    assert "eff1f5" in app.styleSheet() 
    print("Window 1 set to Light.")
    
    # Simulate closing (destroy window)
    window1.deleteLater()
    
    # 3. Relaunch MainWindow
    window2 = MainWindow()
    
    # 4. Verify it remembers "Light"
    current = window2.theme_combo.currentText()
    print(f"Window 2 loaded with theme: {current}")
    
    assert current == "Light"
    
    # Cleanup
    settings.clear()
    print("Persistence verification passed.")

if __name__ == "__main__":
    verify_theme_persistence()
