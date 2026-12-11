# Paytm Logo Detection API

This project provides an API for detecting and analyzing the visibility of the Paytm logo in video footage using a machine learning model based on YOLOv8.

## Project Structure

```
paytm-logo-detection-api
├── src
│   ├── api
│   │   ├── __init__.py
│   │   ├── endpoints.py
│   │   └── models.py
│   ├── ml
│   │   ├── __init__.py
│   │   ├── detector.py
│   │   └── analysis.py
│   ├── utils
│   │   ├── __init__.py
│   │   ├── video_processing.py
│   │   └── visualization.py
│   └── main.py
├── tests
│   ├── __init__.py
│   ├── test_api.py
│   └── test_detector.py
├── models
│   └── README.md
├── data
│   ├── samples
│   └── README.md
├── notebooks
│   └── model_training.ipynb
├── requirements.txt
├── Dockerfile
├── .gitignore
└── README.md
```

## Installation

To set up the project, clone the repository and install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

1. Start the API server:

```bash
python src/main.py
```

2. Use the API endpoints to upload video footage and retrieve detection results.

## API Endpoints

- **POST /detect**: Upload a video file to detect the Paytm logo.
- **GET /analysis**: Retrieve analysis results of the logo visibility.

## Model Information

The logo detection model is implemented using YOLOv8 and is trained to identify the Paytm logo in various conditions. For more details on the model architecture and training process, refer to the `models/README.md` file.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.