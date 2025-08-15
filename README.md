# YOLOv8 Person Detection Application

A comprehensive person detection application using YOLOv8 that supports image processing, video analysis, and real-time webcam detection with both command-line and GUI interfaces.

## Features

- **Image Detection**: Process single images to detect and count persons
- **Video Analysis**: Analyze video files with frame-by-frame person detection
- **Live Detection**: Real-time person detection using webcam with periodic summaries
- **Dual Interface**: Both command-line and modern GUI (PyQt6) interfaces
- **Detection Visualization**: Visual bounding boxes and detection results
- **Performance Metrics**: FPS tracking, detection counts, and statistical summaries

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
├── requirements/          # Dependencies
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Installation

### Quick Setup (Recommended)

1. **Clone the repository**:

   ```bash
   git clone <repository-url>
   cd Pad_Project
   ```

2. **Run the setup script**:
   ```bash
   python setup.py
   ```

### Manual Setup

1. **Clone the repository**:

   ```bash
   git clone <repository-url>
   cd Pad_Project
   ```

2. **Create a virtual environment** (recommended):

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Command-Line Interface

Run the main application from project root:

```bash
python run_cli.py
```

Or run directly:

```bash
python src/app.py
```

Choose from three modes:

1. **Image Mode**: Process a single image
2. **Video Mode**: Analyze a video file
3. **Live Mode**: Real-time webcam detection

### GUI Interface

Launch the graphical interface from project root:

```bash
python run_gui.py
```

Or run directly:

```bash
python src/testApp1.py
```

Features:

- Modern dark theme interface
- File selection dialogs
- Real-time video display
- Performance statistics
- Easy navigation between modes

## Model Information

- **Model**: YOLOv8 Nano (yolov8n.pt)
- **Detection Class**: Person (COCO class 0)
- **Performance**: Optimized for real-time detection
- **Accuracy**: Good balance between speed and precision

## Sample Data

The `assets/` folder contains sample images and videos for testing:

- **Images**: `sample1.jpg` to `sample5.jpg`
- **Videos**: `vid1.mp4` to `vid4.mp4`

## Requirements

- Python 3.8+
- OpenCV (cv2)
- Ultralytics YOLO
- PyQt6 (for GUI)
- NumPy

## Performance Features

### Live Detection

- **45-minute summaries**: Automatic periodic reporting
- **Real-time metrics**: FPS, detection counts
- **Continuous operation**: Runs indefinitely until stopped

### Video Analysis

- **Frame-by-frame processing**: Complete video analysis
- **Statistical summaries**: Total and average detection counts
- **Progress tracking**: Real-time processing status

## Controls

### Command-Line Interface

- Follow on-screen prompts
- Press 'q' to quit video/live modes

### GUI Interface

- **Navigation**: Use buttons to switch between modes
- **File Selection**: Built-in file dialogs
- **Live Control**: Start/stop buttons for webcam
- **Back Navigation**: Return to main menu anytime

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- **Ultralytics**: For the excellent YOLOv8 implementation
- **OpenCV**: For computer vision capabilities
- **PyQt6**: For the modern GUI framework
"# PersonDetection" 
