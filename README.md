
# VisionGuard AI
### Real-Time Computer Vision Surveillance & Restricted Zone Intrusion Detection

VisionGuard AI is a real-time computer vision surveillance system that detects and tracks people, monitors restricted areas, identifies intrusion events, and records activities through an automated monitoring pipeline.

## Key Features

- Real-time person detection using YOLOv8
- Object tracking using ByteTrack
- Restricted zone monitoring
- Person entry and exit detection
- Real-time visual intrusion alerts
- Event logging with SQLite
- FastAPI dashboard for event monitoring
- REST API for retrieving event records
- Automated database testing with Pytest

## System Architecture

Camera Input → OpenCV → YOLOv8 Detection → ByteTrack Tracking → Restricted Zone Detection → Event Logging → SQLite Database → FastAPI Dashboard

## Technology Stack

| Category | Technology |
|---|---|
| Programming | Python |
| Computer Vision | OpenCV |
| Object Detection | YOLOv8 |
| Object Tracking | ByteTrack |
| Numerical Processing | NumPy |
| Backend API | FastAPI |
| Database | SQLite |
| Testing | Pytest |

## Project Demo

### Restricted Zone Intrusion Alert

A person detected inside the restricted area triggers a visual alert.

![Restricted Zone Alert](https://github.com/hamad-niaz/VisionGuard-AI/blob/main/docs/normal-monitoring.png)

### Normal Monitoring

Person detection and tracking outside the restricted area.

![Normal Monitoring](https://github.com/hamad-niaz/VisionGuard-AI/blob/main/docs/restricted-zone-alert.png)

### Event Monitoring Dashboard

The FastAPI dashboard displays recorded intrusion events.

![Dashboard Records](https://github.com/hamad-niaz/VisionGuard-AI/blob/main/docs/dashboard-records-2.png)

![Dashboard Records](https://github.com/hamad-niaz/VisionGuard-AI/blob/main/docs/dashboard-records-1.png)

## Project Structure

```text
VisionGuard-AI/
├── data/
├── docs/
│   └── screenshots/
├── models/
├── notebooks/
├── src/
│   ├── main.py
│   ├── video_processor.py
│   ├── object_detector.py
│   ├── object_tracker.py
│   ├── zone_detector.py
│   └── api.py
├── tests/
│   └── test_database.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/hamad-niaz/VisionGuard-AI.git
cd VisionGuard-AI
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Monitoring System

```bash
python src/zone_detector.py
```

Press `Q` to stop monitoring.

The YOLOv8 model weights are downloaded automatically when required.

## Run the FastAPI Dashboard

```bash
uvicorn src.api:app --reload
```

Open the dashboard:

http://127.0.0.1:8000

API events:

http://127.0.0.1:8000/api/events

Interactive API documentation:

http://127.0.0.1:8000/docs

## Run Tests

```bash
python -m pytest tests/ -v
```

## Database Events

The SQLite database stores:

- Tracking ID
- Event type (ZONE_ENTRY / ZONE_EXIT)
- Event timestamp

## Testing Results

Database test suite: 3 tests passed.

The monitoring pipeline was tested using a webcam, including person detection, tracking, restricted-zone monitoring, event recording, and dashboard verification.

## Future Improvements

- Improved zone boundary stability
- Enhanced event reporting
- Deployment and containerization

## Author

Hamad Niaz

AI/ML Engineer | Computer Vision | Deep Learning | Generative AI
