def extract_frames(video_path, output_folder, frame_rate=1):
    import cv2
    import os

    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    video_capture = cv2.VideoCapture(video_path)
    frame_count = 0
    success, image = video_capture.read()

    while success:
        if frame_count % frame_rate == 0:
            frame_filename = os.path.join(output_folder, f"frame_{frame_count}.jpg")
            cv2.imwrite(frame_filename, image)
        success, image = video_capture.read()
        frame_count += 1

    video_capture.release()


def prepare_data_for_analysis(frames_folder):
    import os

    frame_files = [f for f in os.listdir(frames_folder) if f.endswith('.jpg')]
    frame_files.sort()  # Sort files to maintain order
    return frame_files


def load_video(video_path):
    import cv2

    video_capture = cv2.VideoCapture(video_path)
    return video_capture


def release_video(video_capture):
    video_capture.release()