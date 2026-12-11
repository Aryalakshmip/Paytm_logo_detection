from ultralytics import YOLO
import cv2
import numpy as np
import os

class LogoDetector:
    def __init__(self, model_path=None):
        if model_path:
            self.model = YOLO(model_path)
        else:
            # Default to a model path or handle the case when no model is provided
            self.model = None
            print("Warning: No model path provided. Detection functionality will be limited.")
    
    def load_image(self, image_file):
        # Convert the uploaded file to an image
        image_np = np.frombuffer(image_file.read(), np.uint8)
        return cv2.imdecode(image_np, cv2.IMREAD_COLOR)

    def detect(self, image):
        if self.model is None:
            return []  # Return empty detections if no model is loaded
        results = self.model(image)
        return self._process_results(results)

    def _process_results(self, results):
        detections = []
        for result in results:
            boxes = result.boxes.xyxy.numpy() if hasattr(result.boxes, 'xyxy') else []
            confs = result.boxes.conf.numpy() if hasattr(result.boxes, 'conf') else []
            
            for i, box in enumerate(boxes):
                confidence = confs[i] if i < len(confs) else 0.0
                visibility = self.classify_visibility({'confidence': float(confidence)})
                detections.append({
                    'box': box.tolist(),
                    'confidence': float(confidence),
                    'visibility': visibility
                })
        return detections

    def classify_visibility(self, result):
        confidence = result.get('confidence', 0)
        if confidence > 0.8:
            return 'Fully Visible'
        elif confidence > 0.5:
            return 'Partially Visible'
        else:
            return 'Not Visible'

    def process_image(self, image_path):
        image = cv2.imread(image_path)
        results = self.detect(image)
        return results

    def save_results(self, results, output_dir):
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        for i, result in enumerate(results):
            output_path = os.path.join(output_dir, f'result_{i}.jpg')
            cv2.imwrite(output_path, result)  # Save the processed image

# Example usage:
# detector = LogoDetector('path/to/your/model.pt')
# results = detector.process_image('path/to/image.jpg')
# visibility = detector.classify_visibility(results)
# detector.save_results(results, 'output/directory')