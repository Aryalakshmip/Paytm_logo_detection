class VisibilityAnalyzer:
    def __init__(self):
        pass
        
    def analyze(self, detections):
        visibility_counts = {
            "fully_visible": 0,
            "partially_visible": 0,
            "not_visible": 0
        }

        for detection in detections:
            if detection['visibility'] == 'Fully Visible':
                visibility_counts["fully_visible"] += 1
            elif detection['visibility'] == 'Partially Visible':
                visibility_counts["partially_visible"] += 1
            else:
                visibility_counts["not_visible"] += 1

        return self.generate_report(visibility_counts)
        
    def generate_report(self, visibility_counts):
        report = {
            "fully_visible_count": visibility_counts['fully_visible'],
            "partially_visible_count": visibility_counts['partially_visible'],
            "not_visible_count": visibility_counts['not_visible'],
            "summary": (
                f"Visibility Report:\n"
                f"Fully Visible: {visibility_counts['fully_visible']}\n"
                f"Partially Visible: {visibility_counts['partially_visible']}\n"
                f"Not Visible: {visibility_counts['not_visible']}\n"
            )
        }
        return report


def classify_visibility(detection):
    if detection['confidence'] > 0.8:
        return 'fully_visible'
    elif detection['confidence'] > 0.5:
        return 'partially_visible'
    else:
        return 'not_visible'