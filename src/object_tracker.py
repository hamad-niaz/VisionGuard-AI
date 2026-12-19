
import cv2
import time
from ultralytics import YOLO


def main():

    # Load YOLO model
    model = YOLO("yolov8n.pt")

    # Open webcam
    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        print("Error: Webcam not found!")
        return

    print("VisionGuard AI - Object Tracking Started")
    print("Press Q to stop.")

    previous_time = time.time()

    while True:

        # Read frame
        success, frame = camera.read()

        if not success:
            break

        # Run YOLO tracking with ByteTrack
        results = model.track(
            frame,
            persist=True,
            tracker="bytetrack.yaml",
            conf=0.4,
            verbose=False
        )

        # Draw tracking boxes and IDs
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

        # Show tracking output
        cv2.imshow(
            "VisionGuard AI - Object Tracking",
            annotated_frame
        )

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    camera.release()
    cv2.destroyAllWindows()

    print("Tracking Stopped!")


if __name__ == "__main__":
    main()
