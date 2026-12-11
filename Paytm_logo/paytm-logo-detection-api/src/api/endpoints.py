from flask import Blueprint, request, jsonify
from src.ml.detector import detect_logo
from src.ml.analysis import analyze_detection

api = Blueprint('api', __name__)

@api.route('/detect', methods=['POST'])
def detect():
    video_file = request.files.get('video')
    if not video_file:
        return jsonify({'error': 'No video file provided'}), 400
    
    detection_results = detect_logo(video_file)
    return jsonify(detection_results), 200

@api.route('/analyze', methods=['POST'])
def analyze():
    detection_data = request.json
    if not detection_data:
        return jsonify({'error': 'No detection data provided'}), 400
    
    analysis_results = analyze_detection(detection_data)
    return jsonify(analysis_results), 200