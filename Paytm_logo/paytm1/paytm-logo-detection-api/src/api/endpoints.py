from flask import Flask, request, jsonify
from ..ml.detector import LogoDetector  # Changed from src.ml.detector
from ..ml.analysis import VisibilityAnalyzer  # If you're using this

app = Flask(__name__)
logo_detector = LogoDetector()
visibility_analyzer = VisibilityAnalyzer()

@app.route('/detect', methods=['POST'])
def detect_logo():
    if 'image' not in request.files:
        return jsonify({'error': 'No image file provided'}), 400

    image_file = request.files['image']
    image = logo_detector.load_image(image_file)
    detections = logo_detector.detect(image)

    return jsonify({'detections': detections}), 200

@app.route('/analyze', methods=['POST'])
def analyze_visibility():
    if 'image' not in request.files:
        return jsonify({'error': 'No image file provided'}), 400

    image_file = request.files['image']
    image = logo_detector.load_image(image_file)
    detections = logo_detector.detect(image)
    visibility_report = visibility_analyzer.analyze(detections)

    return jsonify({'visibility_report': visibility_report}), 200

def register_endpoints(app):
    # This function will register all endpoints to the provided Flask app
    app.add_url_rule('/detect', 'detect_logo', detect_logo, methods=['POST'])
    app.add_url_rule('/analyze', 'analyze_visibility', analyze_visibility, methods=['POST'])
    
    return app

if __name__ == '__main__':
    app.run(debug=True)