"""
Audio capture module for Jarvis Eyes and Ears.
"""

import pyaudio
import numpy as np
import threading
import time


class AudioCapture:
    def __init__(self, chunk_size=1024, sample_rate=44100, format=pyaudio.paInt16, channels=1):
        self.chunk_size = chunk_size
        self.sample_rate = sample_rate
        self.format = format
        self.channels = channels
        self.audio = pyaudio.PyAudio()
        self.stream = None
        self.is_recording = False
        self.voice_activity = False
        self.recording_thread = None

    def start(self):
        """Start audio capture."""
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

    def stop(self):
        """Stop audio capture."""
        self.is_recording = False
        if self.recording_thread:
            self.recording_thread.join()
        if self.stream:
            self.stream.stop_stream()
            self.stream.close()
        self.audio.terminate()

    def _record(self):
        """Internal method to record audio."""
        while self.is_recording:
            data = self.stream.read(self.chunk_size)
            # Simple voice activity detection
            audio_data = np.frombuffer(data, dtype=np.int16)
            volume = np.linalg.norm(audio_data) / len(audio_data)
            self.voice_activity = volume > 500  # Threshold for voice activity
            time.sleep(0.01)

    def has_voice_activity(self):
        """Check if voice activity is detected."""
        return self.voice_activity

    def capture_audio(self):
        """Capture audio data."""
        if self.stream:
            return self.stream.read(self.sample_rate)  # 1 second of audio
        return None