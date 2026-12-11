# Paytm Logo Detection

A Streamlit application for finding Paytm logo appearances in uploaded video. It samples frames, runs a YOLOv8 detector, and displays detection summaries, a timeline, and annotated example frames.

## Folder structure

```text
paytm/
├── app.py                         # Streamlit interface and results dashboard
├── requirements.txt               # Dependencies for the top-level app
├── utils/
│   ├── detector.py                # Loads YOLO weights and detects logos in frames
│   └── video_processor.py         # Samples video frames and saves annotated examples
├── Paytm_logo/
│   ├── frame_*.jpg                # 1,935 extracted video frames; names include frame/time
│   ├── paytm-logo-detection-api/  # Flask API prototype
│   │   ├── src/                   # API, detection, analysis, and video utilities
│   │   ├── tests/                 # API and detector tests
│   │   ├── data/                  # Data notes/sample placeholder
│   │   ├── models/                # Model documentation
│   │   └── notebooks/             # Model training notebook
│   └── paytm1/
│       └── paytm-logo-detection-api/  # Another API project snapshot
│           ├── src/                   # API, ML, and utility modules
│           ├── tests/                 # API and detector tests
│           ├── data/                  # Small train/validation/test samples and video
│           ├── models/                # Model documentation
│           ├── notebooks/             # Model training notebook
│           └── app.py                 # Separate Streamlit dashboard prototype
├── models/                         # Expected by the top-level app; add best.pt here
└── assets/sample_results/          # Created by the app for annotated frames
```

`models/` and `assets/sample_results/` are not present initially. The nested API projects are separate from the top-level Streamlit app and have their own requirements and README files.

## Requirements

- Python 3.8 or later
- A YOLOv8-compatible Paytm logo model weights file
- Packages listed in `requirements.txt`

## Setup

From this folder, create and activate a virtual environment, then install dependencies:

```bash
python -m venv .venv
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

Install packages and add your model weights at `models/best.pt`:

```bash
python -m pip install -r requirements.txt
```

The model path can also be changed in the app's sidebar. The top-level detector raises an error if the selected model file does not exist.

## Run the app

```bash
streamlit run app.py
```

Upload a video (`.mp4`, `.avi`, `.mov`, or `.mkv`), adjust the confidence threshold and frame sampling interval, then select **Process Video**. The dashboard shows detected instances, visibility summaries, confidence distribution, and a timeline. Detection data can be downloaded as CSV.

The app samples one frame for every configured interval and saves up to 10 annotated frames with detections under `assets/sample_results/`. The `Paytm_logo/frame_*.jpg` files are existing extracted frames and are not automatically loaded by the app.

## Detection output

Each detection includes the frame index and timestamp, bounding box position and dimensions, confidence score, and a visibility label. Frames with no detections do not produce detection rows.
