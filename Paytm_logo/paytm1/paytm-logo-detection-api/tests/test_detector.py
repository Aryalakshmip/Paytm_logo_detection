import unittest
from src.ml.detector import LogoDetector

class TestLogoDetector(unittest.TestCase):

    def setUp(self):
        self.detector = LogoDetector()

    def test_detect_logo(self):
        # Test detection on a sample image
        image_path = 'data/images/test/sample3.jpg'
        results = self.detector.detect(image_path)
        self.assertIsNotNone(results)
        self.assertGreater(len(results), 0, "No logos detected in the image.")

    def test_visibility_classification(self):
        # Test visibility classification
        image_path = 'data/images/test/sample3.jpg'
        results = self.detector.detect(image_path)
        for result in results:
            visibility = self.detector.classify_visibility(result)
            self.assertIn(visibility, ['Fully Visible', 'Partially Visible', 'Not Visible'])

    def test_invalid_image(self):
        # Test detection on an invalid image path
        image_path = 'data/images/test/invalid_image.jpg'
        with self.assertRaises(FileNotFoundError):
            self.detector.detect(image_path)

if __name__ == '__main__':
    unittest.main()