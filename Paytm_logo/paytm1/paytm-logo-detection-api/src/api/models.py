from pydantic import BaseModel
from typing import List, Optional

class LogoDetectionRequest(BaseModel):
    image_path: str
    video_path: Optional[str] = None

class LogoVisibilityResponse(BaseModel):
    fully_visible_count: int
    partially_visible_count: int
    not_visible_count: int
    timestamps: List[str]

class DetectionResult(BaseModel):
    logo_detected: bool
    visibility: str  # "fully_visible", "partially_visible", "not_visible"
    bounding_box: Optional[List[int]]  # [x_min, y_min, x_max, y_max] if logo_detected is True
    confidence: float  # Confidence score of the detection