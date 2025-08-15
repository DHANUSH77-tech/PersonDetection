import cv2
import os
import time
from ultralytics import YOLO

# Load YOLOv8 model
script_dir = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(script_dir, "..", "models", "yolov8n.pt")
model = YOLO(model_path)  # Use 'yolov8s.pt' for better accuracy

# Function to process images
def process_image(image_path):
    image_path = image_path.strip('"')  # Remove quotes if present
    if not os.path.exists(image_path):
        print(f"❌ Error: File not found - {image_path}")
        return

    image = cv2.imread(image_path)
    if image is None:
        print("❌ Error: Could not read the image. Check the file format or path.")
        return

    results = model(image)
    person_count = sum(1 for obj in results[0].boxes.cls if int(obj) == 0)  # Class 0 = Person

    print(f"✅ Number of persons detected: {person_count}")

    # Display detection results
    for r in results:
        detected_img = r.plot()
        cv2.imshow("Person Detection", detected_img)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

# Function to process videos
def process_video(video_path):
    video_path = video_path.strip('"')  # Remove quotes if present
    if not os.path.exists(video_path):
        print(f"❌ Error: File not found - {video_path}")
        return

    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print("❌ Error: Could not open the video file. Check the format or path.")
        return

    print(f"📽️ Processing video: {video_path}")

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        results = model(frame)
        persons_in_frame = sum(1 for obj in results[0].boxes.cls if int(obj) == 0)

        print(f"👥 Persons detected in frame: {persons_in_frame}")

        # Display video feed with detections
        for r in results:
            frame = r.plot()

        cv2.imshow("Video Person Detection", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):  # Press 'q' to stop
            break

    cap.release()
    cv2.destroyAllWindows()

# Function to process live feed indefinitely with 45-minute summaries
def process_live(segment_minutes=45):
    cap = cv2.VideoCapture(0)  # Open webcam
    if not cap.isOpened():
        print("❌ Error: Could not access the webcam.")
        return

    print("🎥 Live person detection started. Press 'q' to stop.")

    start_time = time.time()
    segment_start_time = start_time  # Track each 45-minute segment
    segment_seconds = segment_minutes * 60  # Convert minutes to seconds

    total_persons_detected = 0
    frame_count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        results = model(frame)
        persons_in_frame = sum(1 for obj in results[0].boxes.cls if int(obj) == 0)

        total_persons_detected += persons_in_frame
        frame_count += 1

        print(f"👥 Persons detected in frame: {persons_in_frame}")

        # Display real-time detection
        for r in results:
            frame = r.plot()

        cv2.imshow("Live Person Detection", frame)

        # Check if 45 minutes have passed
        if time.time() - segment_start_time > segment_seconds:
            avg_persons_per_frame = total_persons_detected / frame_count if frame_count > 0 else 0

            print(f"\n📊 45-Minute Summary:")
            print(f"✅ Total frames processed: {frame_count}")
            print(f"✅ Total person detections: {total_persons_detected}")
            print(f"✅ Average persons per frame: {avg_persons_per_frame:.2f}\n")

            # Reset counters for the next 45-minute segment
            segment_start_time = time.time()
            total_persons_detected = 0
            frame_count = 0

        # Stop if user presses 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("🛑 Live detection stopped by user.")
            break

    cap.release()
    cv2.destroyAllWindows()

# User input for mode selection
print("\n📌 Choose Input Mode:")
print("1️⃣ Image")
print("2️⃣ Video")
print("3️⃣ Live Feed")
choice = input("Enter 1, 2, or 3: ")

if choice == "1":
    img_path = input("📸 Enter image path: ")
    process_image(img_path)
elif choice == "2":
    vid_path = input("🎥 Enter video path: ")
    process_video(vid_path)
elif choice == "3":
    process_live()
else:
    print("❌ Invalid choice. Please enter 1, 2, or 3.")
