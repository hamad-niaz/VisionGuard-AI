
import cv2
import time


def main():

    # Open webcam
    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        print("Error: Could not open webcam!")
        return

    print("VisionGuard AI: Camera Started")
    print("Press Q to stop the camera")

    previous_time = time.time()

    while True:

        # Read camera frame
        success, frame = camera.read()

        if not success:
            print("Error: Could not read frame")
            break

        # Resize frame
        frame = cv2.resize(frame, (640, 480))

        # Convert frame to grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Calculate FPS
        current_time = time.time()
        fps = 1 / max(current_time - previous_time, 0.000001)
        previous_time = current_time

        # Display FPS
        cv2.putText(
            frame,
            f"FPS: {fps:.2f}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        # Display camera feed
        cv2.imshow("VisionGuard AI - Live Camera", frame)

        # Display grayscale feed
        cv2.imshow("Grayscale Camera", gray)

        # Stop when Q is pressed
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    # Release resources
    camera.release()
    cv2.destroyAllWindows()

    print("Camera Stopped!")


if __name__ == "__main__":
    main()
