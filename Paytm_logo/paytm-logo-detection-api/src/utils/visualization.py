def draw_bounding_boxes(image, detections):
    for detection in detections:
        x1, y1, x2, y2, confidence, label = detection
        color = (0, 255, 0)  # Green color for bounding box
        cv2.rectangle(image, (x1, y1), (x2, y2), color, 2)
        cv2.putText(image, f'{label}: {confidence:.2f}', (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)
    return image

def generate_report(detections):
    report = {}
    for detection in detections:
        label = detection[5]
        if label not in report:
            report[label] = 0
        report[label] += 1
    return report