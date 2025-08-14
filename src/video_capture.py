"""
Video capture module for Jarvis Eyes and Ears.
"""

import cv2
import threading
import time
from datetime import datetime


class VideoCapture:
    def __init__(self, device_id=0, resolution=(1920, 1080), fps=30):
        self.device_id = device_id
        self.resolution = resolution
        self.fps = fps
        self.cap = None
        self.is_capturing = False
        self.motion_detected = False
        self.capture_thread = None
        self.last_frame = None
        self.current_frame = None

    def start(self):
        """Start video capture."""
        self.cap = cv2.VideoCapture(self.device_id)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.resolution[0])
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.resolution[1])
        self.cap.set(cv2.CAP_PROP_FPS, self.fps)
        self.is_capturing = True
        self.capture_thread = threading.Thread(target=self._capture)
        self.capture_thread.start()

    def stop(self):
        """Stop video capture."""
        self.is_capturing = False
        if self.capture_thread:
            self.capture_thread.join()
        if self.cap:
            self.cap.release()

    def _capture(self):
        """Internal method to capture video frames."""
        while self.is_capturing:
            ret, frame = self.cap.read()
            if ret:
                self.last_frame = self.current_frame
                self.current_frame = frame

                # Simple motion detection
                if self.last_frame is not None:
                    diff = cv2.absdiff(self.last_frame, self.current_frame)
                    gray = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
                    _, thresh = cv2.threshold(gray, 25, 255, cv2.THRESH_BINARY)
                    self.motion_detected = np.sum(thresh) > 10000  # Threshold for motion

            time.sleep(1 / self.fps)

    def has_motion(self):
        """Check if motion is detected."""
        return self.motion_detected

    def capture_clip(self, duration=5):
        """Capture a video clip."""
        if not self.cap:
            return None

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
        return filename