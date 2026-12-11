def draw_bounding_boxes(image, detections):
    """
    Draw bounding boxes around detected logos on the image.

    Parameters:
    - image: The image on which to draw the bounding boxes.
    - detections: A list of detections, where each detection is a dictionary
      containing 'box' (coordinates) and 'label' (visibility status).

    Returns:
    - The image with bounding boxes drawn.
    """
    import cv2

    for detection in detections:
        box = detection['box']
        label = detection['label']
        color = (0, 255, 0) if label == 'Fully Visible' else (0, 255, 255) if label == 'Partially Visible' else (0, 0, 255)
        
        # Draw the bounding box
        cv2.rectangle(image, (int(box[0]), int(box[1])), (int(box[2]), int(box[3])), color, 2)
        
        # Put the label text
        cv2.putText(image, label, (int(box[0]), int(box[1] - 10)), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

    return image


def visualize_detections(image, detections):
    """
    Visualize the detection results on the image.

    Parameters:
    - image: The original image.
    - detections: A list of detections to visualize.

    Returns:
    - The image with visualized detections.
    """
    image_with_boxes = draw_bounding_boxes(image, detections)
    return image_with_boxes