from ultralytics import YOLO
import cv2
import numpy as np

class LogoDetector:
    def __init__(self, model_path):
        self.model = YOLO(model_path)

    def process_frame(self, frame):
        results = self.model(frame)
        detections = results[0].boxes.xyxy.numpy()  # Get bounding box coordinates
        return detections

    def detect_logo(self, video_path):
        cap = cv2.VideoCapture(video_path)
        detections = []

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            frame_detections = self.process_frame(frame)
            detections.append(frame_detections)

        cap.release()
        return detections

    def analyze_detections(self, detections):
        visibility_results = []
        for frame_detections in detections:
            if len(frame_detections) > 0:
                visibility_results.append("Logo Detected")
            else:
                visibility_results.append("No Logo Detected")
        return visibility_results