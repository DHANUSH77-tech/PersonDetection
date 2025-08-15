# Usage Guide

## Quick Start

### Option 1: Using Launcher Scripts (Recommended)

From the project root directory:

**Command-Line Interface:**
```bash
python run_cli.py
```

**GUI Interface:**
```bash
python run_gui.py
```

### Option 2: Direct Execution

Navigate to the src directory and run:

**Command-Line Interface:**
```bash
cd src
python app.py
```

**GUI Interface:**
```bash
cd src
python testApp1.py
```

## Detailed Usage

### Command-Line Interface (app.py)

1. **Run the application:**
   ```bash
   python run_cli.py
   ```

2. **Choose detection mode:**
   - Enter `1` for Image detection
   - Enter `2` for Video detection  
   - Enter `3` for Live webcam detection

3. **Provide input:**
   - For images: Enter the full path to your image file
   - For videos: Enter the full path to your video file
   - For live: No additional input needed

4. **View results:**
   - Detection windows will open showing bounding boxes
   - Console will display person counts
   - Press 'q' to quit video/live modes

### GUI Interface (testApp1.py)

1. **Launch the GUI:**
   ```bash
   python run_gui.py
   ```

2. **Navigate the interface:**
   - **Select Image**: Choose an image file for detection
   - **Select Video**: Choose a video file for analysis
   - **Start Live Detection**: Begin webcam detection

3. **Features:**
   - Modern dark theme interface
   - Real-time performance metrics
   - Easy file selection dialogs
   - Back navigation to main menu

## Sample Data

Test the application with provided sample data:

**Images:** Located in `assets/images/`
- sample1.jpg through sample5.jpg

**Videos:** Located in `assets/videos/`
- vid1.mp4 through vid4.mp4

## Performance Tips

1. **For better accuracy:** Replace `yolov8n.pt` with `yolov8s.pt` or `yolov8m.pt`
2. **For faster processing:** Ensure good lighting for webcam detection
3. **For large videos:** Consider processing in segments

## Troubleshooting

### Common Issues

1. **Model not found error:**
   - Ensure `yolov8n.pt` is in the `models/` directory
   - Run from project root using launcher scripts

2. **Webcam not accessible:**
   - Check if another application is using the camera
   - Try different camera indices (0, 1, 2, etc.)

3. **PyQt6 import errors:**
   - Install PyQt6: `pip install PyQt6`
   - Use virtual environment for clean dependencies

4. **Performance issues:**
   - Close other applications using camera/GPU
   - Reduce video resolution if needed

### File Path Issues

Always use the launcher scripts (`run_cli.py`, `run_gui.py`) from the project root to avoid path-related issues.

## Output Information

### Detection Metrics
- **Person count**: Number of people detected in current frame/image
- **FPS**: Frames per second (for video/live modes)
- **Total detections**: Cumulative count across all frames
- **Average**: Average persons per frame

### Live Detection Summaries
- Automatic 45-minute summaries
- Total frames processed
- Detection statistics
- Performance metrics
