"""
Text-to-Speech module for Jarvis Eyes and Ears (Argus).
This module provides lightweight TTS functionality suitable for Raspberry Pi.
"""

import pyttsx3
import logging
import threading
from src.config_manager import ConfigManager


class TTSManager:
    def __init__(self):
        self.config = ConfigManager()
        self.logger = logging.getLogger(__name__)
        
        # Initialize TTS engine
        try:
            self.engine = pyttsx3.init()
            self._configure_engine()
            self.logger.info("TTS engine initialized successfully")
        except Exception as e:
            self.logger.error(f"Failed to initialize TTS engine: {e}")
            self.engine = None

    def _configure_engine(self):
        """Configure the TTS engine with appropriate settings."""
        if not self.engine:
            return
            
        # Get configuration settings
        rate = self.config.getint("TTS", "rate", 200)  # Words per minute
        volume = self.config.getfloat("TTS", "volume", 0.9)  # Volume level (0.0 to 1.0)
        voice_id = self.config.get("TTS", "voice", "")  # Voice ID
        
        # Apply settings
        self.engine.setProperty('rate', rate)
        self.engine.setProperty('volume', volume)
        
        # Set voice if specified
        if voice_id:
            voices = self.engine.getProperty('voices')
            for voice in voices:
                if voice_id in voice.id:
                    self.engine.setProperty('voice', voice.id)
                    break

    def speak(self, text: str, blocking: bool = True):
        """
        Convert text to speech and play it.
        
        Args:
            text (str): The text to convert to speech
            blocking (bool): If True, block until speech is finished
        """
        if not self.engine:
            self.logger.error("TTS engine not available")
            return
            
        try:
            self.logger.info(f"Speaking: {text}")
            
            if blocking:
                self.engine.say(text)
                self.engine.runAndWait()
            else:
                # For non-blocking speech, we need to run in a separate thread
                threading.Thread(target=self._speak_async, args=(text,), daemon=True).start()
                
        except Exception as e:
            self.logger.error(f"Error in TTS: {e}")

    def _speak_async(self, text: str):
        """Internal method to speak asynchronously."""
        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            self.logger.error(f"Error in async TTS: {e}")

    def set_rate(self, rate: int):
        """
        Set the speech rate.
        
        Args:
            rate (int): Words per minute
        """
        if self.engine:
            self.engine.setProperty('rate', rate)
            self.logger.info(f"TTS rate set to {rate}")

    def set_volume(self, volume: float):
        """
        Set the speech volume.
        
        Args:
            volume (float): Volume level (0.0 to 1.0)
        """
        if self.engine and 0.0 <= volume <= 1.0:
            self.engine.setProperty('volume', volume)
            self.logger.info(f"TTS volume set to {volume}")

    def get_voices(self):
        """
        Get available voices.
        
        Returns:
            list: List of available voices
        """
        if self.engine:
            return self.engine.getProperty('voices')
        return []

    def set_voice(self, voice_id: str):
        """
        Set the voice.
        
        Args:
            voice_id (str): The ID of the voice to use
        """
        if not self.engine:
            return
            
        voices = self.engine.getProperty('voices')
        for voice in voices:
            if voice_id in voice.id:
                self.engine.setProperty('voice', voice.id)
                self.logger.info(f"TTS voice set to {voice.name}")
                return
        
        self.logger.warning(f"Voice with ID {voice_id} not found")