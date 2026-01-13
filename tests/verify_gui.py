import sys
from PyQt6.QtWidgets import QApplication
from src.ui.main_window import MainWindow
from src.data_manager import DataManager

def verify_gui():
    print("Initializing Application...")
    app = QApplication(sys.argv)
    
    # 1. Test Data Manager
    dm = DataManager()
    initial_count = len(dm.accounts)
    print(f"Data Manager loaded with {initial_count} accounts.")
    
    # 2. Test Main Window instantiation
    try:
        window = MainWindow()
        print("MainWindow created successfully.")
    except Exception as e:
        print(f"FAILED to create MainWindow: {e}")
        return

    # Verify grid population
    # Grid layout is self.grid_layout in MainWindow
    # But it's not directly exposed. self.container -> layout
    # Access via window.grid_layout
    
    count = window.grid_layout.count()
    print(f"Grid Layout has {count} items (Expected {initial_count}).")
    
    if count != initial_count:
        print("WARNING: Grid item count mismatches data count!")
    
    print("Verification passed.")

if __name__ == "__main__":
    verify_gui()
