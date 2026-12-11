import unittest
from src.ml.detector import LogoDetector

class TestLogoDetector(unittest.TestCase):
    def setUp(self):
        self.detector = LogoDetector()

    def test_load_model(self):
        model_loaded = self.detector.load_model()
        self.assertTrue(model_loaded, "Model should be loaded successfully.")

    def test_detect_logo(self):
        test_frame = "path/to/test/frame.jpg"  # Replace with actual test frame path
        detections = self.detector.detect_logo(test_frame)
        self.assertIsInstance(detections, list, "Detections should be a list.")
        self.assertGreater(len(detections), 0, "There should be at least one detection.")

    def test_process_video(self):
        test_video = "path/to/test/video.mp4"  # Replace with actual test video path
        results = self.detector.process_video(test_video)
        self.assertIsInstance(results, list, "Results should be a list.")
        self.assertGreater(len(results), 0, "There should be results from video processing.")

if __name__ == '__main__':
    unittest.main()