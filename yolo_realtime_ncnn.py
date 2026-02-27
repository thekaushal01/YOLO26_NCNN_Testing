import cv2
import time
from ultralytics import YOLO


# CONFIG (Optimized for CPU)
CAMERA_INDEX = 0
CAPTURE_WIDTH = 640
CAPTURE_HEIGHT = 480
INFERENCE_SIZE = 416


# Load NCNN Model
print("Loading NCNN model...")
model = YOLO("./yolo26n_ncnn_model")
print("Model Loaded Successfully !")


# Initialize Webcam
cap = cv2.VideoCapture(CAMERA_INDEX, cv2.CAP_DSHOW)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, CAPTURE_WIDTH)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, CAPTURE_HEIGHT)
cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)  # We are to Reduce latency

if not cap.isOpened():
    print("-->Error: Cannot access webcam")
    exit()


# These are FPS Calculation Variables
prev_time = 0
fps = 0
fps_avg = 0

print("Starting Real-Time Detection... Press 'Q' to Exit")

# MAIN LOOP (Core Logic!)
while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Resize frame (We are using to reduce CPU load)
    frame = cv2.resize(frame, (CAPTURE_WIDTH, CAPTURE_HEIGHT))

    # Optimized inference
    results = model(
        frame,
        imgsz=INFERENCE_SIZE,
        verbose=False
    )

    annotated_frame = results[0].plot()

    # Smooth FPS Calculation
    current_time = time.time()
    fps = 1 / (current_time - prev_time) if prev_time != 0 else 0
    prev_time = current_time

    fps_avg = (fps_avg * 0.9) + (fps * 0.1)

    # Display FPS
    cv2.putText(
        annotated_frame,
        f"FPS: {int(fps_avg)}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    # Window Display
    cv2.imshow("YOLO26n NCNN - Optimized CPU Mode", annotated_frame)

    # Exit on Q
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()
print("Program Closed Successfully !")