from pydantic import BaseModel
from typing import List, Optional

class LogoDetectionResult(BaseModel):
    frame_number: int
    logo_visible: bool
    visibility_classification: str
    bounding_box: Optional[List[float]]  # [x_min, y_min, x_max, y_max]

class LogoDetectionResponse(BaseModel):
    results: List[LogoDetectionResult]
    total_frames: int
    processed_frames: int
    detection_time: float  # Time taken for detection in seconds

class VisibilityAnalysisResult(BaseModel):
    classification: str  # e.g., "fully visible", "partially visible", "not visible"
    confidence_score: float  # Confidence score for the classification
    details: str  # Additional details or notes about the analysis