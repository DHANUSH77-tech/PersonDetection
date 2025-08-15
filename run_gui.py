#!/usr/bin/env python3
"""
Launcher script for the GUI interface of YOLOv8 Person Detection Application.
Run this from the project root directory.
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# Import and run the GUI application
if __name__ == "__main__":
    from testApp1 import QApplication, MainApp
    
    app = QApplication(sys.argv)
    window = MainApp()
    window.show()
    sys.exit(app.exec())
