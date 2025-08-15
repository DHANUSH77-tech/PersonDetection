import sys
import cv2
import os
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QPushButton, QFileDialog,
    QLabel, QMessageBox, QStackedWidget, QHBoxLayout, QStatusBar, QScrollArea
)
from PyQt6.QtGui import QPixmap, QImage, QFont, QColor, QPalette
from PyQt6.QtCore import Qt, QTimer, QElapsedTimer
from ultralytics import YOLO

# Load YOLOv8 model
script_dir = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(script_dir, "..", "models", "yolov8n.pt")
model = YOLO(model_path)  # Use 'yolov8s.pt' for better accuracy

class MainApp(QMainWindow):
    def __init__(self):
        super().__init__()

        # Window Properties
        self.setWindowTitle("YOLOv8 Person Detection")
        self.setGeometry(100, 100, 1200, 800)

        # Set a modern color palette
        self.setStyleSheet("""
            QMainWindow {
                background-color: #2E3440;
            }
            QPushButton {
                background-color: #4C566A;
                color: #ECEFF4;
                font-size: 16px;
                padding: 10px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #5E81AC;
            }
            QLabel {
                color: #ECEFF4;
                font-size: 18px;
            }
            QStatusBar {
                color: #ECEFF4;
                font-size: 14px;
            }
        """)

        # Main Layout
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.layout = QVBoxLayout(self.central_widget)

        # Stacked widget to switch views
        self.stacked_widget = QStackedWidget()
        self.layout.addWidget(self.stacked_widget)

        # Home Page (Main Menu)
        self.home_page = QWidget()
        self.home_layout = QVBoxLayout(self.home_page)
        self.home_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.image_button = QPushButton("Select Image")
        self.video_button = QPushButton("Select Video")
        self.live_button = QPushButton("Start Live Detection")

        self.image_button.clicked.connect(self.select_image)
        self.video_button.clicked.connect(self.select_video)
        self.live_button.clicked.connect(self.start_live)

        self.home_layout.addWidget(self.image_button)
        self.home_layout.addWidget(self.video_button)
        self.home_layout.addWidget(self.live_button)
        self.stacked_widget.addWidget(self.home_page)

        # Image/Video Display Page
        self.display_page = QWidget()
        self.display_layout = QVBoxLayout(self.display_page)

        self.scroll_area = QScrollArea()
        self.image_label = QLabel("Detection Output")
        self.image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.scroll_area.setWidget(self.image_label)
        self.scroll_area.setWidgetResizable(True)
        self.display_layout.addWidget(self.scroll_area)

        self.back_button = QPushButton("Back to Home")
        self.back_button.clicked.connect(self.show_home)
        self.display_layout.addWidget(self.back_button)
        self.stacked_widget.addWidget(self.display_page)

        # Live Video Page
        self.live_page = QWidget()
        self.live_layout = QVBoxLayout(self.live_page)

        self.live_label = QLabel("Live Detection Running...")
        self.live_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.live_layout.addWidget(self.live_label)

        self.stop_live_button = QPushButton("Stop Live Detection")
        self.stop_live_button.clicked.connect(self.stop_live)
        self.live_layout.addWidget(self.stop_live_button)

        self.stacked_widget.addWidget(self.live_page)

        # Status Bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Ready")

        # Detection variables
        self.cap = None
        self.timer = QTimer()
        self.elapsed_timer = QElapsedTimer()
        self.frame_count = 0
        self.total_persons = 0  # Total persons detected across all frames
        self.persons_in_frame = 0  # Persons detected in the current frame

    # Function to display UI pages
    def show_home(self):
        self.stacked_widget.setCurrentWidget(self.home_page)

    def show_display(self):
        self.stacked_widget.setCurrentWidget(self.display_page)

    def show_live(self):
        self.stacked_widget.setCurrentWidget(self.live_page)

    # Function to process images
    def select_image(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Select Image", "", "Images (*.png *.jpg *.jpeg)")
        if file_path:
            self.process_image(file_path)

    def process_image(self, image_path):
        if not os.path.exists(image_path):
            QMessageBox.critical(self, "Error", "File not found!")
            return

        image = cv2.imread(image_path)
        if image is None:
            QMessageBox.critical(self, "Error", "Could not read the image. Check the format.")
            return

        results = model(image)
        self.persons_in_frame = sum(1 for obj in results[0].boxes.cls if int(obj) == 0)

        for r in results:
            detected_img = r.plot()

        self.display_image(detected_img)
        QMessageBox.information(self, "Detection Result", f"Persons detected: {self.persons_in_frame}")
        self.show_display()

    # Function to process videos
    def select_video(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Select Video", "", "Videos (*.mp4 *.avi *.mov)")
        if file_path:
            self.process_video(file_path)

    def process_video(self, video_path):
        if not os.path.exists(video_path):
            QMessageBox.critical(self, "Error", "File not found!")
            return

        self.cap = cv2.VideoCapture(video_path)
        if not self.cap.isOpened():
            QMessageBox.critical(self, "Error", "Could not open the video file.")
            return

        self.frame_count = 0
        self.total_persons = 0
        self.elapsed_timer.start()
        self.show_display()
        self.timer.timeout.connect(self.update_video_feed)
        self.timer.start(30)  # Update every 30ms

    def update_video_feed(self):
        ret, frame = self.cap.read()
        if not ret:
            self.timer.stop()
            self.cap.release()
            avg_persons = self.total_persons / self.frame_count if self.frame_count > 0 else 0
            QMessageBox.information(self, "Video Ended", f"Total persons detected: {self.total_persons}\nAverage persons per frame: {avg_persons:.2f}")
            self.show_home()
            return

        results = model(frame)
        self.persons_in_frame = sum(1 for obj in results[0].boxes.cls if int(obj) == 0)
        self.total_persons += self.persons_in_frame

        for r in results:
            frame = r.plot()

        self.display_image(frame)
        self.frame_count += 1
        elapsed_time = self.elapsed_timer.elapsed() / 1000.0  # Convert to seconds
        fps = self.frame_count / elapsed_time
        self.status_bar.showMessage(f"FPS: {fps:.2f} | Persons in frame: {self.persons_in_frame} | Total persons: {self.total_persons}")

    # Function to process live feed
    def start_live(self):
        self.cap = cv2.VideoCapture(0)  # Open webcam
        if not self.cap.isOpened():
            QMessageBox.critical(self, "Error", "Could not access the webcam.")
            return

        self.frame_count = 0
        self.total_persons = 0
        self.elapsed_timer.start()
        self.show_live()
        self.timer.timeout.connect(self.update_live_feed)
        self.timer.start(30)  # Update every 30ms

    def stop_live(self):
        if self.cap:
            self.timer.stop()
            self.cap.release()
        avg_persons = self.total_persons / self.frame_count if self.frame_count > 0 else 0
        QMessageBox.information(self, "Live Detection Ended", f"Total persons detected: {self.total_persons}\nAverage persons per frame: {avg_persons:.2f}")
        self.show_home()

    def update_live_feed(self):
        ret, frame = self.cap.read()
        if not ret:
            self.timer.stop()
            self.cap.release()
            QMessageBox.warning(self, "Error", "Live feed ended.")
            self.show_home()
            return

        results = model(frame)
        self.persons_in_frame = sum(1 for obj in results[0].boxes.cls if int(obj) == 0)
        self.total_persons += self.persons_in_frame

        for r in results:
            frame = r.plot()

        self.display_image(frame)
        self.frame_count += 1
        elapsed_time = self.elapsed_timer.elapsed() / 1000.0  # Convert to seconds
        fps = self.frame_count / elapsed_time
        self.status_bar.showMessage(f"FPS: {fps:.2f} | Persons in frame: {self.persons_in_frame} | Total persons: {self.total_persons}")

    # Function to display images
    def display_image(self, frame):
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        height, width, channel = frame.shape
        bytes_per_line = 3 * width
        q_image = QImage(frame.data, width, height, bytes_per_line, QImage.Format.Format_RGB888)
        pixmap = QPixmap.fromImage(q_image)

        # Adjust window size based on image size
        self.resize(width, height)

        if self.stacked_widget.currentWidget() == self.live_page:
            self.live_label.setPixmap(pixmap)
            self.live_label.setScaledContents(True)
        else:
            self.image_label.setPixmap(pixmap)
            self.image_label.setScaledContents(True)
            self.image_label.resize(pixmap.size())

# Run the application
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainApp()
    window.show()
    sys.exit(app.exec())