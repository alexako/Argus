"""
Configuration manager for Jarvis Eyes and Ears.
"""

import configparser
import os
from typing import Any


class ConfigManager:
    def __init__(self, config_path="config/settings.ini"):
        self.config_path = config_path
        self.config = configparser.ConfigParser()
        self.load_config()

    def load_config(self):
        """Load configuration from file."""
        if os.path.exists(self.config_path):
            self.config.read(self.config_path)
        else:
            # Create default config if file doesn't exist
            self.create_default_config()
            self.save_config()

    def create_default_config(self):
        """Create default configuration."""
        self.config["AUDIO"] = {
            "input_device": "USB Microphone",
            "output_device": "Default Speaker",
            "sample_rate": "44100",
            "chunk_size": "1024"
        }
        
        self.config["VIDEO"] = {
            "capture_device": "AI RPi Camera",
            "resolution": "1920x1080",
            "fps": "30"
        }
        
        self.config["API"] = {
            "server_url": "http://localhost:8000",
            "timeout": "30"
        }
        
        self.config["DETECTION"] = {
            "vad_threshold": "0.5",
            "motion_threshold": "100"
        }
        
        self.config["LOGGING"] = {
            "level": "INFO",
            "file": "logs/jarvis-eyes-and-ears.log"
        }
        
        self.config["FEATURES"] = {
            "enable_video_capture": "true",
            "enable_motion_detection": "true",
            "enable_face_detection": "false"
        }

    def save_config(self):
        """Save configuration to file."""
        with open(self.config_path, 'w') as configfile:
            self.config.write(configfile)

    def get(self, section: str, key: str, fallback: Any = None) -> Any:
        """Get configuration value."""
        try:
            return self.config.get(section, key)
        except (configparser.NoSectionError, configparser.NoOptionError):
            return fallback

    def getint(self, section: str, key: str, fallback: int = 0) -> int:
        """Get integer configuration value."""
        try:
            return self.config.getint(section, key)
        except (configparser.NoSectionError, configparser.NoOptionError):
            return fallback

    def getfloat(self, section: str, key: str, fallback: float = 0.0) -> float:
        """Get float configuration value."""
        try:
            return self.config.getfloat(section, key)
        except (configparser.NoSectionError, configparser.NoOptionError):
            return fallback

    def getboolean(self, section: str, key: str, fallback: bool = False) -> bool:
        """Get boolean configuration value."""
        try:
            return self.config.getboolean(section, key)
        except (configparser.NoSectionError, configparser.NoOptionError):
            return fallback

    def set(self, section: str, key: str, value: Any):
        """Set configuration value."""
        if not self.config.has_section(section):
            self.config.add_section(section)
        self.config.set(section, key, str(value))
        self.save_config()