"""
Enhanced Video capture module for Jarvis Eyes and Ears.
"""

import cv2
import threading
import time
import logging
import numpy as np
from datetime import datetime
from src.config_manager import ConfigManager


class VideoCapture:
    def __init__(self):
        self.config = ConfigManager()
        self.device_id = 0  # Default camera
        resolution_str = self.config.get("VIDEO", "resolution", "1920x1080")
        self.resolution = tuple(map(int, resolution_str.split('x')))
        self.fps = self.config.getint("VIDEO", "fps", 30)
        self.cap = None
        self.is_capturing = False
        self.motion_detected = False
        self.capture_thread = None
        self.last_frame = None
        self.current_frame = None
        self.motion_threshold = self.config.getint("DETECTION", "motion_threshold", 100)
        self.logger = logging.getLogger(__name__)

    def start(self):
        """Start video capture."""
        try:
            self.cap = cv2.VideoCapture(self.device_id)
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.resolution[0])
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.resolution[1])
            self.cap.set(cv2.CAP_PROP_FPS, self.fps)
            
            if not self.cap.isOpened():
                raise Exception("Could not open camera")
                
            self.is_capturing = True
            self.capture_thread = threading.Thread(target=self._capture)
            self.capture_thread.start()
            self.logger.info("Video capture started")
        except Exception as e:
            self.logger.error(f"Error starting video capture: {e}")

    def stop(self):
        """Stop video capture."""
        self.is_capturing = False
        if self.capture_thread:
            self.capture_thread.join()
        if self.cap:
            self.cap.release()
        self.logger.info("Video capture stopped")

    def _capture(self):
        """Internal method to capture video frames."""
        while self.is_capturing:
            try:
                ret, frame = self.cap.read()
                if ret:
                    self.last_frame = self.current_frame
                    self.current_frame = frame

                    # Simple motion detection
                    if self.last_frame is not None and \
                       self.config.getboolean("FEATURES", "enable_motion_detection", True):
                        diff = cv2.absdiff(self.last_frame, self.current_frame)
                        gray = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
                        _, thresh = cv2.threshold(gray, 25, 255, cv2.THRESH_BINARY)
                        self.motion_detected = np.sum(thresh) > self.motion_threshold

                time.sleep(1 / self.fps)
            except Exception as e:
                self.logger.error(f"Error in video capture: {e}")
                time.sleep(0.1)  # Prevent tight loop if error occurs

    def has_motion(self):
        """Check if motion is detected."""
        return self.motion_detected

    def capture_clip(self, duration=5):
        """Capture a video clip."""
        if not self.cap or not self.cap.isOpened():
            self.logger.error("Camera not available for clip capture")
            return None

        try:
            # Calculate number of frames to capture
            frames_to_capture = int(self.fps * duration)
            clip = []

            for _ in range(frames_to_capture):
                ret, frame = self.cap.read()
                if ret:
                    clip.append(frame)
                time.sleep(1 / self.fps)

            # Save clip to file
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"video_clips/clip_{timestamp}.mp4"

            # Create video writer
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            out = cv2.VideoWriter(filename, fourcc, self.fps, self.resolution)

            # Write frames to file
            for frame in clip:
                out.write(frame)

            out.release()
            self.logger.info(f"Video clip saved: {filename}")
            return filename
        except Exception as e:
            self.logger.error(f"Error capturing video clip: {e}")
            return None