import cv2
import os
import numpy as np
from pathlib import Path
import time

class VideoProcessor:
    def __init__(self, detector, sample_rate=5, save_samples=True):
        """
        Initialize the video processor
        
        Args:
            detector: The logo detector instance
            sample_rate: Process 1 frame for every N frames (for performance)
            save_samples: Whether to save sample frames with detections
        """
        self.detector = detector
        self.sample_rate = sample_rate
        self.save_samples = save_samples
        self.total_frames = 0
        
        # Create directory for sample images
        if save_samples:
            self.sample_dir = Path(__file__).parent.parent / 'assets' / 'sample_results'
            os.makedirs(self.sample_dir, exist_ok=True)
        
    def process_video(self, video_path, progress_callback=None):
        """
        Process a video file to detect logos
        
        Args:
            video_path: Path to the video file
            progress_callback: Optional callback function to report progress
            
        Returns:
            List of detection results with timestamps
        """
        cap = cv2.VideoCapture(video_path)
        if not cap.isOpened():
            raise ValueError(f"Could not open video at {video_path}")
        
        # Get video properties
        fps = cap.get(cv2.CAP_PROP_FPS)
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        self.total_frames = total_frames
        
        # Initialize results
        results = []
        frame_index = 0
        sample_count = 0
        max_samples = 10  # Maximum number of sample frames to save
        
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break
            
            # Process only every Nth frame for performance
            if frame_index % self.sample_rate == 0:
                # Calculate timestamp in seconds
                timestamp = frame_index / fps
                
                # Detect logo in the current frame
                detections = self.detector.detect(frame)
                
                # Add timestamp to detections
                for detection in detections:
                    detection['timestamp'] = timestamp
                    detection['frame_idx'] = frame_index
                    results.append(detection)
                
                # Save sample frames with detections (up to max_samples)
                if self.save_samples and detections and sample_count < max_samples:
                    self._save_sample_frame(frame, detections, frame_index)
                    sample_count += 1
                
                # Call progress callback if provided
                if progress_callback:
                    progress_callback(total_frames, total_frames, frame_index)
            
            frame_index += 1
            
            # Update progress periodically
            if progress_callback and frame_index % 30 == 0:
                progress_callback(total_frames, total_frames, frame_index)
        
        # Release resources
        cap.release()
        
        return results
    
    def _save_sample_frame(self, frame, detections, frame_index):
        """Save a frame with bounding boxes for visualization"""
        # Create a copy of the frame to avoid modifying the original
        annotated_frame = frame.copy()
        
        # Draw bounding boxes on the frame
        for detection in detections:
            x = detection['x']
            y = detection['y']
            w = detection['width']
            h = detection['height']
            conf = detection['confidence']
            visibility = detection['visibility']
            
            # Determine color based on visibility (green for fully visible, yellow for partially)
            color = (0, 255, 0) if visibility == "fully_visible" else (0, 255, 255)
            
            # Draw rectangle and label
            cv2.rectangle(annotated_frame, (x, y), (x + w, y + h), color, 2)
            label = f"{visibility}: {conf:.2f}"
            cv2.putText(annotated_frame, label, (x, y - 10), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)
        
        # Save the annotated frame
        output_path = os.path.join(self.sample_dir, f"detection_frame_{frame_index}.jpg")
        cv2.imwrite(output_path, annotated_frame)
        
        return output_path