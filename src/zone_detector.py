
import cv2
import time
import sqlite3
import numpy as np
from pathlib import Path
from datetime import datetime
from ultralytics import YOLO


BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "visionguard.db"


def setup_database():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DB_PATH)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tracking_id INTEGER NOT NULL,
            event_type TEXT NOT NULL,
            event_time TEXT NOT NULL
        )
    """)

    connection.commit()
    return connection


def save_event(connection, tracking_id, event_type):
    event_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    connection.execute("""
        INSERT INTO events (tracking_id, event_type, event_time)
        VALUES (?, ?, ?)
    """, (tracking_id, event_type, event_time))

    connection.commit()

    print(f"[EVENT SAVED] Person {tracking_id} | {event_type} | {event_time}")


def main():
    connection = setup_database()

    model = YOLO("yolov8n.pt")
    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        print("Error: Webcam not found!")
        connection.close()
        return

    # Centered restricted zone for 640x480 frame
    restricted_zone = np.array([
        [160, 100],
        [480, 100],
        [480, 450],
        [160, 450]
    ], dtype=np.int32)

    person_status = {}
    previous_time = time.time()

    print("VisionGuard AI - Monitoring Started")
    print("Restricted zone: Center of camera frame")
    print("Press Q to stop.")

    try:
        while True:
            success, frame = camera.read()

            if not success:
                print("Error reading webcam frame!")
                break

            frame = cv2.resize(frame, (640, 480))

            results = model.track(
                frame,
                persist=True,
                tracker="bytetrack.yaml",
                conf=0.25,
                classes=[0],
                verbose=False
            )

            overlay = frame.copy()

            cv2.fillPoly(
                overlay,
                [restricted_zone],
                (0, 0, 255)
            )

            frame = cv2.addWeighted(
                overlay, 0.15, frame, 0.85, 0
            )

            cv2.polylines(
                frame,
                [restricted_zone],
                True,
                (0, 0, 255),
                3
            )

            cv2.putText(
                frame,
                "RESTRICTED ZONE",
                (175, 125),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 0, 255),
                2
            )

            alert_active = False
            detected_count = 0

            boxes = results[0].boxes

            if boxes is not None:
                for box in boxes:

                    x1, y1, x2, y2 = map(
                        int, box.xyxy[0].tolist()
                    )

                    detected_count += 1

                    # Center point of person bounding box
                    center_x = (x1 + x2) // 2
                    center_y = (y1 + y2) // 2

                    position = cv2.pointPolygonTest(
                        restricted_zone,
                        (center_x, center_y),
                        False
                    )

                    inside = position >= 0

                    # Tracking ID
                    tracking_id = None

                    if box.id is not None:
                        tracking_id = int(box.id[0])

                    was_inside = False

                    if tracking_id is not None:
                        was_inside = person_status.get(
                            tracking_id, False
                        )

                        if inside and not was_inside:
                            save_event(
                                connection,
                                tracking_id,
                                "ZONE_ENTRY"
                            )

                        elif not inside and was_inside:
                            save_event(
                                connection,
                                tracking_id,
                                "ZONE_EXIT"
                            )

                        person_status[tracking_id] = inside

                    if inside:
                        alert_active = True
                        color = (0, 0, 255)
                        label = "RESTRICTED ZONE ALERT"

                    else:
                        color = (0, 255, 0)
                        label = "PERSON"

                    cv2.rectangle(
                        frame,
                        (x1, y1),
                        (x2, y2),
                        color,
                        2
                    )

                    cv2.circle(
                        frame,
                        (center_x, center_y),
                        5,
                        color,
                        -1
                    )

                    cv2.putText(
                        frame,
                        label,
                        (x1, max(y1 - 10, 20)),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.55,
                        color,
                        2
                    )

                    if tracking_id is not None:
                        cv2.putText(
                            frame,
                            f"ID: {tracking_id}",
                            (x1, min(y2 + 20, 465)),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.5,
                            color,
                            2
                        )

            if alert_active:
                cv2.putText(
                    frame,
                    "RESTRICTED ZONE ALERT!",
                    (20, 80),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 0, 255),
                    2
                )
            else:
                cv2.putText(
                    frame,
                    "STATUS: MONITORING",
                    (20, 80),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 0),
                    2
                )

            cv2.putText(
                frame,
                f"Persons Detected: {detected_count}",
                (20, 115),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.55,
                (255, 255, 255),
                2
            )

            current_time = time.time()
            fps = 1 / max(current_time - previous_time, 0.000001)
            previous_time = current_time

            cv2.putText(
                frame,
                f"FPS: {fps:.2f}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 255),
                2
            )

            cv2.imshow(
                "VisionGuard AI - Restricted Zone",
                frame
            )

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    finally:
        camera.release()
        cv2.destroyAllWindows()
        connection.close()
        print("VisionGuard AI - Monitoring Stopped!")


if __name__ == "__main__":
    main()
