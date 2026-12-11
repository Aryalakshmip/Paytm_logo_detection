# Paytm Logo Detection API

This project aims to develop an automated solution for detecting and analyzing the visibility of the Paytm logo in cricket match footage. The API provides endpoints for logo detection and visibility analysis, enabling Paytm to evaluate the effectiveness of its advertisements during live broadcasts.

## Project Structure

- **src/**: Contains the source code for the application.
  - **api/**: Defines the API endpoints and data models.
    - `endpoints.py`: Handles requests for logo detection and visibility analysis.
    - `models.py`: Contains request and response schemas.
  - **ml/**: Implements the machine learning logic for logo detection.
    - `detector.py`: Processes images and detects the Paytm logo.
    - `analysis.py`: Analyzes detection results and generates reports.
  - **utils/**: Provides utility functions for video processing and visualization.
    - `video_processing.py`: Extracts frames from video files and prepares data for analysis.
    - `visualization.py`: Visualizes detection results by drawing bounding boxes around detected logos.
  - `main.py`: Entry point of the application that sets up the Flask app and registers API endpoints.

- **tests/**: Contains unit tests for the application.
  - `test_api.py`: Tests for the API endpoints.
  - `test_detector.py`: Tests for the logo detection logic.

- **models/**: Documentation about the trained models used in the project.

- **data/**: Contains sample images, labels, and videos for testing.
  - **images/**: Sample images for training, validation, and testing.
  - **labels/**: Corresponding label files indicating logo positions and visibility.
  - **videos/**: Sample video footage for testing logo detection.

- **notebooks/**: Jupyter notebook for training the logo detection model.

- **requirements.txt**: Lists the dependencies required for the project.

- **Dockerfile**: Instructions for building a Docker image for the application.

- **.gitignore**: Specifies files and directories to be ignored by Git.

## Setup Instructions

1. Clone the repository:
   ```
   git clone <repository-url>
   cd paytm-logo-detection-api
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the application:
   ```
   python src/main.py
   ```

## Usage

Once the application is running, you can access the API endpoints to perform logo detection and visibility analysis. Refer to the API documentation for detailed usage instructions.

## Contributing

Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.