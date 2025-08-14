"""
Enhanced Audio player module for Jarvis Eyes and Ears.
"""

import pyaudio
import threading
import time
import logging
import io
from src.config_manager import ConfigManager


class AudioPlayer:
    def __init__(self):
        self.config = ConfigManager()
        self.chunk_size = self.config.getint("AUDIO", "chunk_size", 1024)
        self.sample_rate = self.config.getint("AUDIO", "sample_rate", 44100)
        self.format = pyaudio.paInt16
        self.channels = 1
        self.audio = pyaudio.PyAudio()
        self.stream = None
        self.logger = logging.getLogger(__name__)

    def play_response(self, audio_data: bytes):
        """Play audio response from Jarvis server."""
        if not audio_data:
            self.logger.warning("No audio data to play")
            return

        try:
            # Open stream for playback
            self.stream = self.audio.open(
                format=self.format,
                channels=self.channels,
                rate=self.sample_rate,
                output=True
            )

            # Play audio in chunks
            for i in range(0, len(audio_data), self.chunk_size):
                chunk = audio_data[i:i + self.chunk_size]
                self.stream.write(chunk)

            # Close stream
            self.stream.stop_stream()
            self.stream.close()
            self.logger.info("Audio response played successfully")
        except Exception as e:
            self.logger.error(f"Error playing audio response: {e}")

    def play_preprogrammed_response(self, text: str):
        """Play pre-programmed text response using text-to-speech."""
        # This would integrate with a TTS library like gTTS or pyttsx3
        # For now, we'll just print the text
        print(f"Pre-programmed response: {text}")
        self.logger.info(f"Pre-programmed response played: {text}")

    def play_text_response(self, text: str):
        """
        Play text response using text-to-speech.
        
        Args:
            text (str): The text to convert to speech and play
        """
        try:
            # This would integrate with a TTS library
            # For now, we'll just print the text and simulate audio playback
            print(f"Playing TTS: {text}")
            self.logger.info(f"TTS response played: {text}")
        except Exception as e:
            self.logger.error(f"Error playing TTS response: {e}")

    def set_volume(self, volume: float):
        """
        Set playback volume (0.0 to 1.0).
        
        Args:
            volume (float): Volume level between 0.0 and 1.0
        """
        # Implementation would depend on the audio system
        # This is a placeholder
        if 0.0 <= volume <= 1.0:
            self.logger.info(f"Volume set to {volume}")
        else:
            self.logger.warning("Volume must be between 0.0 and 1.0")

    def __del__(self):
        """Clean up audio resources."""
        try:
            self.audio.terminate()
        except Exception as e:
            self.logger.error(f"Error terminating audio: {e}")