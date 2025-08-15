#!/usr/bin/env python3
"""
Setup script for YOLOv8 Person Detection Application
"""

import os
import sys
import subprocess

def install_requirements():
    """Install required packages from requirements.txt"""
    try:
        print("📦 Installing required packages...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Requirements installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing requirements: {e}")
        return False

def check_model():
    """Check if YOLO model exists"""
    model_path = os.path.join("models", "yolov8n.pt")
    if os.path.exists(model_path):
        print("✅ YOLO model found!")
        return True
    else:
        print("⚠️  YOLO model not found. It will be downloaded automatically on first run.")
        return True

def main():
    """Main setup function"""
    print("🚀 Setting up YOLOv8 Person Detection Application")
    print("=" * 50)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required!")
        sys.exit(1)
    
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    
    # Install requirements
    if not install_requirements():
        sys.exit(1)
    
    # Check model
    check_model()
    
    print("\n🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Run CLI version: python run_cli.py")
    print("2. Run GUI version: python run_gui.py")
    print("3. Read documentation: docs/USAGE.md")
    
    print("\n💡 Tips:")
    print("- Use sample images in assets/images/ for testing")
    print("- Use sample videos in assets/videos/ for testing")
    print("- Check docs/DEVELOPMENT.md for development info")

if __name__ == "__main__":
    main()
