def extract_frames(video_path, frame_rate=1):
    import cv2
    import os

    if not os.path.exists(video_path):
        raise FileNotFoundError(f"The video file {video_path} does not exist.")

    video_capture = cv2.VideoCapture(video_path)
    frames = []
    frame_count = 0

    while True:
        success, frame = video_capture.read()
        if not success:
            break
        if frame_count % frame_rate == 0:
            frames.append(frame)
        frame_count += 1

    video_capture.release()
    return frames

def preprocess_frame(frame):
    import cv2

    # Resize frame to the input size expected by the model
    resized_frame = cv2.resize(frame, (640, 640))  # Assuming the model expects 640x640 input
    normalized_frame = resized_frame / 255.0  # Normalize to [0, 1]
    return normalized_frame

def save_frame(frame, output_path):
    import cv2

    cv2.imwrite(output_path, frame)