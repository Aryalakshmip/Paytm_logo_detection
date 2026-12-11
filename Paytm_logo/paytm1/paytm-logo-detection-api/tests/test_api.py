import unittest
from src.api.endpoints import detect_logo, analyze_visibility

class TestLogoDetectionAPI(unittest.TestCase):

    def test_detect_logo(self):
        # Sample input for logo detection
        sample_image_path = 'data/images/test/sample3.jpg'
        response = detect_logo(sample_image_path)
        
        # Check if the response is valid
        self.assertIsNotNone(response)
        self.assertIn('detected', response)
        self.assertIn('visibility', response)

    def test_analyze_visibility(self):
        # Sample input for visibility analysis
        detection_results = {
            'detected': True,
            'bounding_box': [100, 150, 200, 250],  # Example bounding box
        }
        response = analyze_visibility(detection_results)
        
        # Check if the response is valid
        self.assertIsNotNone(response)
        self.assertIn('visibility_status', response)
        self.assertIn('confidence', response)

if __name__ == '__main__':
    unittest.main()