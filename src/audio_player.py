"""
Audio player module for Jarvis Eyes and Ears.
"""

import pyaudio
import threading
import time


class AudioPlayer:
    def __init__(self, chunk_size=1024, sample_rate=44100, format=pyaudio.paInt16, channels=1):
        self.chunk_size = chunk_size
        self.sample_rate = sample_rate
        self.format = format
        self.channels = channels
        self.audio = pyaudio.PyAudio()
        self.stream = None

    def play_response(self, audio_data):
        """Play audio response from Jarvis server."""
        if not audio_data:
            return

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

    def play_preprogrammed_response(self, text):
        """Play pre-programmed text response using text-to-speech."""
        # This would integrate with a TTS library like gTTS or pyttsx3
        # For now, we'll just print the text
        print(f"Pre-programmed response: {text}")

    def set_volume(self, volume):
        """Set playback volume (0.0 to 1.0)."""
        # Implementation would depend on the audio system
        # This is a placeholder
        pass

    def __del__(self):
        """Clean up audio resources."""
        self.audio.terminate()