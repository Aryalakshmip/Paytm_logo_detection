from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_detect_logo():
    response = client.post("/detect-logo", json={"video_path": "data/samples/sample_video.mp4"})
    assert response.status_code == 200
    assert "detection_results" in response.json()

def test_analyze_visibility():
    response = client.post("/analyze-visibility", json={"detection_results": [{"label": "Paytm", "confidence": 0.95}]})
    assert response.status_code == 200
    assert "visibility" in response.json()