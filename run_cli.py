#!/usr/bin/env python3
"""
Launcher script for the command-line interface of YOLOv8 Person Detection Application.
Run this from the project root directory.
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# Import and run the main application
if __name__ == "__main__":
    from app import *
    
    # The app.py script will run automatically when imported
    pass
