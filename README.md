# YOLOv8 Webcam Detection

## Prerequisites

- Python 3.8 or higher
- Webcam/camera connected to your system

## Setup

1. **Create virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies:**
   ```bash
   pip install ultralytics
   ```

3. **Download YOLOv8 model:**
   The script will automatically download `yolov8n.pt` on first run.

## Usage

Run the detection script:
```bash
python main.py
```

The script will:
- Load YOLOv8 nano model
- Start webcam detection (press 'q' to quit)
- Save detection results as `result.jpg`

## Environment Variables

No environment variables required for basic usage.