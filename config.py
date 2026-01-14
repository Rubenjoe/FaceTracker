"""
Configuration file for FaceExpressionAI
Contains all constants and tunable parameters
"""

import os

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
DEMO_DIR = os.path.join(BASE_DIR, "demo")

# Camera Settings
CAMERA_INDEX = 0
FRAME_WIDTH = 1280
FRAME_HEIGHT = 720
FPS = 30

# MediaPipe Settings
MIN_DETECTION_CONFIDENCE = 0.7
MIN_TRACKING_CONFIDENCE = 0.5
MAX_NUM_FACES = 1

# Expression Detection Thresholds
EYE_ASPECT_RATIO_THRESHOLD = 0.20  # Below this = eyes closed
MOUTH_ASPECT_RATIO_THRESHOLD = 0.5  # Above this = mouth open
SMILE_RATIO_THRESHOLD = 1.8  # Mouth width/height ratio
SURPRISE_EYE_THRESHOLD = 0.35  # Wide eyes
SURPRISE_MOUTH_THRESHOLD = 0.7  # Wide open mouth

# Visual Settings
LANDMARK_COLOR = (0, 255, 0)
LANDMARK_THICKNESS = 1
TEXT_COLOR = (255, 255, 255)
TEXT_FONT = 1  # cv2.FONT_HERSHEY_SIMPLEX
TEXT_SCALE = 1.2
TEXT_THICKNESS = 2
BBOX_COLOR = (255, 0, 255)
BBOX_THICKNESS = 2

# Overlay Settings
OVERLAY_ALPHA = 0.7
OVERLAY_SCALE = 0.3  # Scale factor for overlay images

# Performance Settings
SKIP_FRAMES = 1  # Process every Nth frame for better performance
SMOOTHING_WINDOW = 3  # Number of frames to smooth expression detection

# Expression to Asset Mapping
EXPRESSION_ASSETS = {
    "Happy": "happy.png",
    "Surprised": "surprised.png",
    "Sleepy": "sleepy.png",
    "Yawn": "yawn.png"
}

# Debug Mode
DEBUG_MODE = False
SHOW_LANDMARKS = True
SHOW_FPS = True
