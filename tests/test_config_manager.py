"""
Unit tests for the configuration manager module.
"""

import pytest
import os
import tempfile
from src.config_manager import ConfigManager


def test_create_default_config():
    with tempfile.TemporaryDirectory() as tmpdir:
        config_path = os.path.join(tmpdir, "test_config.ini")
        config = ConfigManager(config_path)
        
        # Test that default sections exist
        assert config.config.has_section("AUDIO")
        assert config.config.has_section("VIDEO")
        assert config.config.has_section("API")
        assert config.config.has_section("DETECTION")
        assert config.config.has_section("LOGGING")
        assert config.config.has_section("FEATURES")
        
        # Test some default values
        assert config.get("AUDIO", "input_device") == "USB Microphone"
        assert config.getint("AUDIO", "sample_rate") == 44100
        assert config.getboolean("FEATURES", "enable_video_capture") is True


def test_load_existing_config():
    with tempfile.TemporaryDirectory() as tmpdir:
        config_path = os.path.join(tmpdir, "test_config.ini")
        
        # Create a config file with custom values
        with open(config_path, 'w') as f:
            f.write("""
            [AUDIO]
            input_device = Test Microphone
            sample_rate = 48000
            
            [FEATURES]
            enable_video_capture = false
            """)
        
        # Load the config
        config = ConfigManager(config_path)
        
        # Test that values were loaded correctly
        assert config.get("AUDIO", "input_device") == "Test Microphone"
        assert config.getint("AUDIO", "sample_rate") == 48000
        assert config.getboolean("FEATURES", "enable_video_capture") is False


def test_get_with_fallback():
    with tempfile.TemporaryDirectory() as tmpdir:
        config_path = os.path.join(tmpdir, "test_config.ini")
        config = ConfigManager(config_path)
        
        # Test getting existing value
        assert config.get("AUDIO", "input_device") == "USB Microphone"
        
        # Test getting non-existing value with fallback
        assert config.get("AUDIO", "nonexistent", "default") == "default"
        assert config.getint("AUDIO", "nonexistent", 42) == 42
        assert config.getfloat("AUDIO", "nonexistent", 3.14) == 3.14
        assert config.getboolean("AUDIO", "nonexistent", True) is True


def test_set_and_save():
    with tempfile.TemporaryDirectory() as tmpdir:
        config_path = os.path.join(tmpdir, "test_config.ini")
        config = ConfigManager(config_path)
        
        # Set a new value
        config.set("AUDIO", "test_key", "test_value")
        
        # Verify it's set in memory
        assert config.get("AUDIO", "test_key") == "test_value"
        
        # Create a new config manager to load from file
        new_config = ConfigManager(config_path)
        
        # Verify it was saved to file
        assert new_config.get("AUDIO", "test_key") == "test_value"