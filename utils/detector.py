import os
from pathlib import Path
import cv2
import numpy as np
from ultralytics import YOLO

class PaytmLogoDetector:
    def __init__(self, model_path=None, conf_threshold=0.25):
        """
        Initialize the YOLOv8 logo detector
        
        Args:
            model_path: Path to the YOLOv8 model weights
            conf_threshold: Confidence threshold for detections
        """
        if model_path is None:
            # Use default path if none provided
            model_path = Path(__file__).parent.parent / 'models' / 'best.pt'
            
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model file not found at {model_path}")
            
        self.model = YOLO(model_path)
        self.conf_threshold = conf_threshold
        
    def detect(self, frame):
        """
        Detect Paytm logo in a frame
        
        Args:
            frame: Image frame to process
            
        Returns:
            List of dictionaries containing detection details
        """
        results = self.model.predict(frame, conf=self.conf_threshold, verbose=False)[0]
        detections = []
        
        for box in results.boxes:
            # Get coordinates and confidence
            x1, y1, x2, y2 = box.xyxy[0].cpu().numpy().astype(int)
            confidence = float(box.conf[0].cpu().numpy())
            
            # Calculate width and height
            width = x2 - x1
            height = y2 - y1
            
            # Determine if logo is fully visible or partially visible
            frame_h, frame_w = frame.shape[:2]
            fully_visible = (
                x1 >= 0 and y1 >= 0 and
                x2 < frame_w and y2 < frame_h
            )
            
            visibility = "fully_visible" if fully_visible else "partially_visible"
            
            detections.append({
                'x': int(x1),
                'y': int(y1),
                'width': int(width),
                'height': int(height),
                'confidence': confidence,
                'visibility': visibility
            })
            
        return detections