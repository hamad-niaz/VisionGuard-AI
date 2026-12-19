
import cv2
import time
from ultralytics import YOLO


def main():

    # Load YOLO model
    print("Loading YOLO model...")
    model = YOLO("yolov8n.pt")

    # Open webcam
    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        print("Error: Webcam not found!")
        return

    print("VisionGuard AI Object Detection Started!")
    print("Press Q to stop.")

    previous_time = time.time()

    while True:

        # Read webcam frame
        success, frame = camera.read()

        if not success:
            print("Could not read camera frame.")
            break

        # Run object detection
        results = model(
            frame,
            conf=0.4,
            verbose=False
        )

        # Draw detection boxes and labels
        annotated_frame = results[0].plot()

        # Calculate FPS
        current_time = time.time()
        fps = 1 / max(current_time - previous_time, 0.000001)
        previous_time = current_time

        # Display FPS
        cv2.putText(
            annotated_frame,
            f"FPS: {fps:.2f}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        # Show detection results
        cv2.imshow(
            "VisionGuard AI - Object Detection",
            annotated_frame
        )

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    camera.release()
    cv2.destroyAllWindows()

    print("Object Detection Stopped!")


if __name__ == "__main__":
    main()
