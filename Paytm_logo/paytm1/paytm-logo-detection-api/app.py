import streamlit as st
import pandas as pd
import os
from PIL import Image

# Title and description
st.title("Paytm Logo Visibility Analysis Dashboard")
st.markdown("""
This dashboard provides insights into the visibility of Paytm's logo during ICC match footage.
Use this tool to monitor logo visibility trends, evaluate ad placement effectiveness, and optimize future strategies.
""")

# Sidebar for navigation
st.sidebar.header("Navigation")
options = st.sidebar.radio(
    "Select an option:",
    ["Overview", "Logo Visibility Metrics", "Predicted Images", "Recommendations"]
)

# Load data (replace with actual file paths)
metrics_path = "runs/detect/train/results.png"
conf_matrix_path = "runs/detect/train/confusion_matrix.png"
val_pred_path = "runs/detect/train/val_batch0_pred.jpg"

# Overview Section
if options == "Overview":
    st.subheader("Overview")
    st.markdown("""
    - **Fully Visible:** The logo is entirely within the frame and unobstructed.
    - **Partially Visible:** Only part of the logo is visible or obstructed.
    - **Not Visible:** The logo is not captured in the frame.
    """)
    st.image(metrics_path, caption="Training Results Metrics", use_column_width=True)

# Logo Visibility Metrics Section
elif options == "Logo Visibility Metrics":
    st.subheader("Logo Visibility Metrics")
    
    # Example DataFrame (replace with actual data)
    data = {
        "Visibility": ["Fully Visible", "Partially Visible", "Not Visible"],
        "Occurrences": [120, 45, 35]
    }
    df = pd.DataFrame(data)
    
    st.table(df)
    st.bar_chart(df.set_index("Visibility"))

    if os.path.exists(conf_matrix_path):
        st.image(conf_matrix_path, caption="Confusion Matrix", use_column_width=True)
    else:
        st.warning("Confusion matrix not found.")

# Predicted Images Section
elif options == "Predicted Images":
    st.subheader("Predicted Images")
    
    # Display predicted images (replace with actual paths)
    predicted_images_dir = "runs/detect/predict2/"
    if os.path.exists(predicted_images_dir):
        images = [os.path.join(predicted_images_dir, img) for img in os.listdir(predicted_images_dir) if img.endswith(".jpg")]
        for img_path in images:
            st.image(img_path, caption=os.path.basename(img_path), use_column_width=True)
    else:
        st.warning("No predicted images found.")

# Recommendations Section
elif options == "Recommendations":
    st.subheader("Recommendations")
    st.markdown("""
    - Optimize camera angles to ensure consistent visibility of the Paytm logo.
    - Avoid placing logos in areas prone to obstructions (e.g., near players or umpires).
    - Use high-contrast colors for logos to improve visibility under varying lighting conditions.
    """)

