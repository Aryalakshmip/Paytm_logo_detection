import streamlit as st
import cv2
import numpy as np
import tempfile
import os
import time
import glob
from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import timedelta

# Import our modules
from utils.detector import PaytmLogoDetector
from utils.video_processor import VideoProcessor

# Page configuration
st.set_page_config(
    page_title="Paytm Logo Detection System",
    page_icon="💰",
    layout="wide",
)

# Initialize session state variables
if 'processed' not in st.session_state:
    st.session_state.processed = False
if 'results' not in st.session_state:
    st.session_state.results = None
if 'video_path' not in st.session_state:
    st.session_state.video_path = None
if 'frame_count' not in st.session_state:
    st.session_state.frame_count = 0
if 'sample_images' not in st.session_state:
    st.session_state.sample_images = []

def main():
    st.title("Paytm Logo Detection System")
    
    # Sidebar for controls and settings
    with st.sidebar:
        st.header("Model Settings")
        model_path = st.text_input(
            "Model Path", 
            value=str(Path(__file__).parent / "models" / "best.pt"),
            help="Path to your YOLOv8 model weights"
        )
        
        confidence_threshold = st.slider(
            "Detection Confidence", 
            0.0, 1.0, 0.25, 0.05,
            help="Minimum confidence threshold for logo detections"
        )
        
        sample_rate = st.slider(
            "Processing Rate (frames)", 
            1, 30, 5, 
            help="Process 1 frame every N frames. Higher values are faster but less accurate."
        )
        
        st.header("About")
        st.info("""
        This application detects the Paytm logo in cricket match videos using a YOLOv8 model,
        classifying visibility as fully visible, partially visible, or not visible.
        """)
    
    # Main page content
    tab1, tab2, tab3 = st.tabs(["📤 Upload & Process", "📊 Results Dashboard", "🖼️ Sample Detections"])
    
    # Tab 1: Upload and Process
    with tab1:
        st.header("Upload Cricket Match Footage")
        uploaded_file = st.file_uploader("Choose a video file", type=["mp4", "avi", "mov", "mkv"])
        
        process_btn = st.button("Process Video", type="primary", use_container_width=True)
        
        if uploaded_file is not None:
            # Save uploaded file to temp location
            tfile = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4") 
            tfile.write(uploaded_file.read())
            st.session_state.video_path = tfile.name
            st.success("Video uploaded successfully!")
            
            # Show video preview
            st.video(st.session_state.video_path)
        
        if process_btn and st.session_state.video_path is not None:
            # Clear previous results
            if os.path.exists(str(Path(__file__).parent / "assets" / "sample_results")):
                for f in glob.glob(str(Path(__file__).parent / "assets" / "sample_results" / "*.jpg")):
                    try:
                        os.remove(f)
                    except:
                        pass
            
            # Process the video
            with st.spinner("Processing video..."):
                try:
                    # Initialize the detector with the specified model
                    detector = PaytmLogoDetector(
                        model_path=model_path,
                        conf_threshold=confidence_threshold
                    )
                    
                    # Initialize video processor
                    processor = VideoProcessor(
                        detector, 
                        sample_rate=sample_rate
                    )
                    
                    # Process the video and get results
                    progress_bar = st.progress(0)
                    status_text = st.empty()
                    
                    def update_progress(total, max_value, current):
                        """Callback to update the progress bar"""
                        percentage = int(current / max_value * 100)
                        progress_bar.progress(percentage / 100)
                        status_text.text(f"Processing frame {current}/{max_value} ({percentage}%)")
                    
                    results = processor.process_video(
                        st.session_state.video_path,
                        progress_callback=update_progress
                    )
                    
                    st.session_state.results = results
                    st.session_state.processed = True
                    st.session_state.frame_count = processor.total_frames
                    
                    # Get sample images
                    sample_dir = Path(__file__).parent / "assets" / "sample_results"
                    sample_images = glob.glob(str(sample_dir / "*.jpg"))
                    st.session_state.sample_images = sample_images
                    
                    status_text.text("Processing complete!")
                    progress_bar.progress(100)
                    
                    # Display summary
                    st.success(f"Video processed successfully! {len(results)} logo instances detected.")
                    
                except Exception as e:
                    st.error(f"Error processing video: {str(e)}")
                    st.exception(e)
    
    # Tab 2: Results Dashboard
    with tab2:
        if not st.session_state.processed:
            st.info("Please upload and process a video to view results.")
        else:
            st.header("Detection Results")
            
            # Create a dataframe from results
            if st.session_state.results:
                df = pd.DataFrame(st.session_state.results)
                
                # Summary statistics
                col1, col2, col3 = st.columns(3)
                
                total_frames = st.session_state.frame_count
                processed_frames = total_frames // sample_rate
                
                with col1:
                    st.metric(
                        "Total Detections", 
                        len(df),
                        help="Total number of frames where a Paytm logo was detected"
                    )
                    
                with col2:
                    fully_visible = len(df[df['visibility'] == 'fully_visible'])
                    st.metric(
                        "Fully Visible", 
                        fully_visible,
                        f"{fully_visible / len(df):.1%}" if len(df) > 0 else "0%"
                    )
                    
                with col3:
                    partially_visible = len(df[df['visibility'] == 'partially_visible'])
                    st.metric(
                        "Partially Visible", 
                        partially_visible,
                        f"{partially_visible / len(df):.1%}" if len(df) > 0 else "0%"
                    )
                
                # Video duration and coverage
                video_cap = cv2.VideoCapture(st.session_state.video_path)
                fps = video_cap.get(cv2.CAP_PROP_FPS)
                total_seconds = total_frames / fps
                video_cap.release()
                
                st.info(f"Video Duration: {timedelta(seconds=total_seconds)}, " +
                       f"Logo Visibility: {len(df) * sample_rate / total_frames:.1%} of total time")
                
                # Charts
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("Visibility Distribution")
                    visibility_counts = df['visibility'].value_counts().reset_index()
                    visibility_counts.columns = ['Visibility', 'Count']
                    
                    # Map categories to more readable labels
                    visibility_map = {
                        'fully_visible': 'Fully Visible',
                        'partially_visible': 'Partially Visible'
                    }
                    visibility_counts['Visibility'] = visibility_counts['Visibility'].map(visibility_map)
                    
                    fig = px.pie(
                        visibility_counts, 
                        values='Count', 
                        names='Visibility',
                        color='Visibility',
                        color_discrete_map={
                            'Fully Visible': '#76c7c0',
                            'Partially Visible': '#ded36e'
                        }
                    )
                    fig.update_layout(height=400)
                    st.plotly_chart(fig, use_container_width=True)
                
                with col2:
                    st.subheader("Confidence Distribution")
                    fig = px.histogram(
                        df, 
                        x='confidence', 
                        color='visibility',
                        color_discrete_map={
                            'fully_visible': '#76c7c0',
                            'partially_visible': '#ded36e'
                        },
                        nbins=20,
                        opacity=0.8
                    )
                    fig.update_layout(height=400)
                    st.plotly_chart(fig, use_container_width=True)
                
                # Timeline Analysis
                st.subheader("Logo Appearance Timeline")
                
                # Create bins for the timeline (every 30 seconds)
                bin_size = 30  # seconds
                bins = list(range(0, int(total_seconds) + bin_size, bin_size))
                
                # Count appearances in each bin
                df['time_bin'] = pd.cut(df['timestamp'], bins=bins, right=False)
                timeline_data = df.groupby(['time_bin', 'visibility']).size().reset_index(name='count')
                
                # Pivot for stacked bar chart
                timeline_pivot = timeline_data.pivot_table(
                    index='time_bin', 
                    columns='visibility', 
                    values='count',
                    fill_value=0
                ).reset_index()
                
                # Convert interval to string for x-axis
                timeline_pivot['time_range'] = timeline_pivot['time_bin'].apply(
                    lambda x: f"{int(x.left//60)}:{int(x.left%60):02d} - {int(x.right//60)}:{int(x.right%60):02d}"
                )
                
                # Create stacked bar chart
                fig = go.Figure()
                
                if 'fully_visible' in timeline_pivot.columns:
                    fig.add_trace(go.Bar(
                        x=timeline_pivot['time_range'],
                        y=timeline_pivot['fully_visible'],
                        name='Fully Visible',
                        marker_color='#76c7c0'
                    ))
                
                if 'partially_visible' in timeline_pivot.columns:
                    fig.add_trace(go.Bar(
                        x=timeline_pivot['time_range'],
                        y=timeline_pivot['partially_visible'],
                        name='Partially Visible',
                        marker_color='#ded36e'
                    ))
                
                fig.update_layout(
                    barmode='stack',
                    xaxis_title='Time Range (MM:SS)',
                    yaxis_title='Number of Detections',
                    legend_title='Visibility Type',
                    height=400
                )
                
                st.plotly_chart(fig, use_container_width=True)
                
                # Raw data
                with st.expander("View Raw Detection Data"):
                    # Make timestamps more readable
                    display_df = df.copy()
                    display_df['timestamp'] = display_df['timestamp'].apply(
                        lambda x: str(timedelta(seconds=x)).split('.')[0]
                    )
                    display_df['visibility'] = display_df['visibility'].map(visibility_map)
                    display_df.rename(columns={
                        'timestamp': 'Timestamp',
                        'confidence': 'Confidence',
                        'visibility': 'Visibility',
                        'x': 'X Position',
                        'y': 'Y Position',
                        'width': 'Width',
                        'height': 'Height',
                        'frame_idx': 'Frame Index'
                    }, inplace=True)
                    
                    st.dataframe(display_df, use_container_width=True)
                    
                    # Download button for CSV
                    csv = display_df.to_csv(index=False)
                    st.download_button(
                        "Download CSV", 
                        data=csv, 
                        file_name="paytm_logo_detections.csv", 
                        mime="text/csv"
                    )
    
    # Tab 3: Sample Detections
    with tab3:
        if not st.session_state.processed:
            st.info("Please upload and process a video to view sample detections.")
        elif not st.session_state.sample_images:
            st.warning("No sample images were generated during processing.")
        else:
            st.header("Sample Frames with Logo Detections")
            
            # Display sample images in a grid
            cols = st.columns(2)
            
            for i, img_path in enumerate(st.session_state.sample_images):
                with cols[i % 2]:
                    st.image(img_path, caption=f"Detection {i+1}", use_column_width=True)
                    
                    # Get frame number from filename
                    frame_num = os.path.basename(img_path).replace("detection_frame_", "").replace(".jpg", "")
                    
                    # Find corresponding detection data
                    if st.session_state.results:
                        detection_data = [d for d in st.session_state.results if d.get('frame_idx') == int(frame_num)]
                        if detection_data:
                            conf = detection_data[0]['confidence']
                            vis = detection_data[0]['visibility']
                            timestamp = detection_data[0]['timestamp']
                            st.text(f"Time: {str(timedelta(seconds=timestamp)).split('.')[0]}")
                            st.text(f"Confidence: {conf:.2f}, Visibility: {vis}")

if __name__ == "__main__":
    main()