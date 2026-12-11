def analyze_detection_results(detection_results):
    visibility_classes = {
        'fully_visible': 0,
        'partially_visible': 0,
        'not_visible': 0
    }
    
    for result in detection_results:
        if result['confidence'] >= 0.75:
            visibility_classes['fully_visible'] += 1
        elif 0.5 <= result['confidence'] < 0.75:
            visibility_classes['partially_visible'] += 1
        else:
            visibility_classes['not_visible'] += 1
            
    return visibility_classes


def generate_report(visibility_classes):
    report = (
        f"Visibility Analysis Report:\n"
        f"Fully Visible: {visibility_classes['fully_visible']}\n"
        f"Partially Visible: {visibility_classes['partially_visible']}\n"
        f"Not Visible: {visibility_classes['not_visible']}\n"
    )
    return report