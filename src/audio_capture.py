"""
Enhanced Audio capture module for Jarvis Eyes and Ears.
"""

import pyaudio
import numpy as np
import threading
import time
import logging
from src.config_manager import ConfigManager


class AudioCapture:
    def __init__(self):
        self.config = ConfigManager()
        self.chunk_size = self.config.getint("AUDIO", "chunk_size", 1024)
        self.sample_rate = self.config.getint("AUDIO", "sample_rate", 44100)
        self.format = pyaudio.paInt16
        self.channels = 1
        self.audio = pyaudio.PyAudio()
        self.stream = None
        self.is_recording = False
        self.voice_activity = False
        self.recording_thread = None
        self.vad_threshold = self.config.getfloat("DETECTION", "vad_threshold", 0.5)
        self.logger = logging.getLogger(__name__)

    def start(self):
        """Start audio capture."""
        try:
            self.stream = self.audio.open(
                format=self.format,
                channels=self.channels,
                rate=self.sample_rate,
                input=True,
                frames_per_buffer=self.chunk_size
            )
            self.is_recording = True
            self.recording_thread = threading.Thread(target=self._record)
            self.recording_thread.start()
            self.logger.info("Audio capture started")
        except Exception as e:
            self.logger.error(f"Error starting audio capture: {e}")

    def stop(self):
        """Stop audio capture."""
        self.is_recording = False
        if self.recording_thread:
            self.recording_thread.join()
        if self.stream:
            self.stream.stop_stream()
            self.stream.close()
        self.logger.info("Audio capture stopped")

    def _record(self):
        """Internal method to record audio."""
        while self.is_recording:
            try:
                data = self.stream.read(self.chunk_size)
                # Simple voice activity detection
                audio_data = np.frombuffer(data, dtype=np.int16)
                volume = np.linalg.norm(audio_data) / len(audio_data)
                self.voice_activity = volume > 500  # Threshold for voice activity
                time.sleep(0.01)
            except Exception as e:
                self.logger.error(f"Error in audio recording: {e}")
                time.sleep(0.1)  # Prevent tight loop if error occurs

    def has_voice_activity(self):
        """Check if voice activity is detected."""
        return self.voice_activity

    def capture_audio(self):
        """Capture audio data."""
        if self.stream:
            try:
                return self.stream.read(self.sample_rate)  # 1 second of audio
            except Exception as e:
                self.logger.error(f"Error capturing audio: {e}")
                return None
        return None