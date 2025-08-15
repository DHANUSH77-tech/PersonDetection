# Development Guide

## Project Structure

```
Pad_Project/
├── src/                    # Source code
│   ├── app.py             # Command-line interface
│   └── testApp1.py        # GUI interface (PyQt6)
├── assets/                # Sample data
│   ├── images/            # Sample images for testing
│   └── videos/            # Sample videos for testing
├── models/                # YOLO model files
│   └── yolov8n.pt        # YOLOv8 nano model
├── docs/                  # Documentation
│   ├── USAGE.md          # Usage instructions
│   └── DEVELOPMENT.md    # This file
├── requirements/          # Dependencies (future use)
├── run_cli.py            # CLI launcher script
├── run_gui.py            # GUI launcher script
├── requirements.txt       # Python dependencies
├── .gitignore            # Git ignore rules
├── LICENSE               # MIT License
└── README.md             # Project overview
```

## Code Architecture

### app.py (Command-Line Interface)
- **Functions:**
  - `process_image()`: Single image detection
  - `process_video()`: Video file analysis
  - `process_live()`: Real-time webcam detection
- **Features:**
  - Interactive mode selection
  - Error handling for file paths
  - 45-minute summaries for live detection

### testApp1.py (GUI Interface)
- **Class:** `MainApp(QMainWindow)`
- **Pages:**
  - Home page: Mode selection
  - Display page: Image/video results
  - Live page: Webcam detection
- **Features:**
  - Modern dark theme
  - Real-time performance metrics
  - File selection dialogs

## Development Setup

1. **Clone and setup:**
   ```bash
   git clone <repository-url>
   cd Pad_Project
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Development workflow:**
   ```bash
   # Test CLI
   python run_cli.py
   
   # Test GUI
   python run_gui.py
   
   # Direct testing
   cd src
   python app.py
   python testApp1.py
   ```

## Adding New Features

### Adding New Detection Models

1. **Add model file:**
   ```bash
   # Place new model in models/ directory
   cp yolov8s.pt models/
   ```

2. **Update model loading:**
   ```python
   # In src/app.py and src/testApp1.py
   model_path = os.path.join(script_dir, "..", "models", "yolov8s.pt")
   model = YOLO(model_path)
   ```

### Adding New Detection Classes

1. **Modify detection logic:**
   ```python
   # Current: Class 0 = Person
   person_count = sum(1 for obj in results[0].boxes.cls if int(obj) == 0)
   
   # Example: Add car detection (Class 2)
   car_count = sum(1 for obj in results[0].boxes.cls if int(obj) == 2)
   ```

2. **Update UI displays:**
   - Modify console output in `app.py`
   - Update GUI labels in `testApp1.py`

### Adding New Input Sources

1. **For CLI (app.py):**
   ```python
   def process_rtsp(rtsp_url):
       cap = cv2.VideoCapture(rtsp_url)
       # Similar to process_live() but with RTSP stream
   ```

2. **For GUI (testApp1.py):**
   ```python
   def select_rtsp(self):
       url, ok = QInputDialog.getText(self, 'RTSP Stream', 'Enter RTSP URL:')
       if ok and url:
           self.process_rtsp_stream(url)
   ```

## Code Style Guidelines

### Python Style
- Follow PEP 8 conventions
- Use descriptive variable names
- Add docstrings for functions
- Handle exceptions gracefully

### GUI Development
- Maintain consistent styling
- Use meaningful widget names
- Implement proper error dialogs
- Ensure responsive design

## Testing

### Manual Testing
1. **Test with sample data:**
   ```bash
   # Use provided samples
   python run_cli.py
   # Select option 1, enter: assets/images/sample1.jpg
   ```

2. **Test error conditions:**
   - Invalid file paths
   - Unsupported file formats
   - Camera access issues

### Adding Automated Tests
```python
# Future: tests/test_detection.py
import unittest
from src.app import process_image

class TestDetection(unittest.TestCase):
    def test_image_processing(self):
        result = process_image("assets/images/sample1.jpg")
        self.assertIsNotNone(result)
```

## Performance Optimization

### Model Optimization
- Use appropriate model size (nano/small/medium/large)
- Consider ONNX conversion for faster inference
- Implement batch processing for multiple images

### GUI Optimization
- Use threading for long-running operations
- Implement progress bars for video processing
- Optimize image display scaling

## Deployment

### Creating Executables
```bash
# Install PyInstaller
pip install pyinstaller

# Create CLI executable
pyinstaller --onefile run_cli.py

# Create GUI executable
pyinstaller --onefile --windowed run_gui.py
```

### Docker Deployment
```dockerfile
# Future: Dockerfile
FROM python:3.9-slim
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . /app
WORKDIR /app
CMD ["python", "run_cli.py"]
```

## Contributing

1. **Fork the repository**
2. **Create feature branch:** `git checkout -b feature-name`
3. **Make changes and test thoroughly**
4. **Update documentation if needed**
5. **Submit pull request with clear description**

## Common Development Tasks

### Adding Dependencies
```bash
# Add to requirements.txt
echo "new-package>=1.0.0" >> requirements.txt
pip install -r requirements.txt
```

### Updating Model Paths
- Always use relative paths from script directory
- Use `os.path.join()` for cross-platform compatibility
- Test both direct execution and launcher scripts

### Debugging Tips
- Use print statements for CLI debugging
- Use QMessageBox for GUI debugging
- Check console output for error messages
- Verify file paths and permissions
