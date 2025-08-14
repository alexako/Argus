"""
Unit tests for the TTS manager module.
"""

import pytest
from unittest.mock import patch, MagicMock
from src.tts_manager import TTSManager


@patch('src.tts_manager.pyttsx3')
def test_tts_manager_initialization(mock_pyttsx3):
    # Mock the pyttsx3 engine
    mock_engine = MagicMock()
    mock_pyttsx3.init.return_value = mock_engine
    
    # Create TTSManager instance
    tts_manager = TTSManager()
    
    # Verify pyttsx3.init was called
    mock_pyttsx3.init.assert_called_once()
    
    # Verify engine was configured
    assert tts_manager.engine == mock_engine


@patch('src.tts_manager.pyttsx3')
def test_tts_manager_speak(mock_pyttsx3):
    # Mock the pyttsx3 engine
    mock_engine = MagicMock()
    mock_pyttsx3.init.return_value = mock_engine
    
    # Create TTSManager instance
    tts_manager = TTSManager()
    
    # Test speak method
    test_text = "Hello, this is a test."
    tts_manager.speak(test_text)
    
    # Verify engine methods were called
    mock_engine.say.assert_called_once_with(test_text)
    mock_engine.runAndWait.assert_called_once()


@patch('src.tts_manager.pyttsx3')
def test_tts_manager_speak_async(mock_pyttsx3):
    # Mock the pyttsx3 engine
    mock_engine = MagicMock()
    mock_pyttsx3.init.return_value = mock_engine
    
    # Create TTSManager instance
    tts_manager = TTSManager()
    
    # Test speak method with blocking=False
    test_text = "Hello, this is a test."
    tts_manager.speak(test_text, blocking=False)
    
    # For async, we can't easily verify the internal thread execution
    # but we can verify that no exceptions were raised during the call


@patch('src.tts_manager.pyttsx3')
def test_tts_manager_set_rate(mock_pyttsx3):
    # Mock the pyttsx3 engine
    mock_engine = MagicMock()
    mock_pyttsx3.init.return_value = mock_engine
    
    # Create TTSManager instance
    tts_manager = TTSManager()
    
    # Test set_rate method
    test_rate = 150
    tts_manager.set_rate(test_rate)
    
    # Verify engine method was called
    mock_engine.setProperty.assert_called_with('rate', test_rate)


@patch('src.tts_manager.pyttsx3')
def test_tts_manager_set_volume(mock_pyttsx3):
    # Mock the pyttsx3 engine
    mock_engine = MagicMock()
    mock_pyttsx3.init.return_value = mock_engine
    
    # Create TTSManager instance
    tts_manager = TTSManager()
    
    # Test set_volume method
    test_volume = 0.8
    tts_manager.set_volume(test_volume)
    
    # Verify engine method was called
    mock_engine.setProperty.assert_called_with('volume', test_volume)


@patch('src.tts_manager.pyttsx3')
def test_tts_manager_get_voices(mock_pyttsx3):
    # Mock the pyttsx3 engine
    mock_engine = MagicMock()
    mock_pyttsx3.init.return_value = mock_engine
    
    # Create TTSManager instance
    tts_manager = TTSManager()
    
    # Mock voices list
    mock_voices = [MagicMock(), MagicMock()]
    mock_engine.getProperty.return_value = mock_voices
    
    # Test get_voices method
    voices = tts_manager.get_voices()
    
    # Verify engine method was called
    mock_engine.getProperty.assert_called_with('voices')
    assert voices == mock_voices


@patch('src.tts_manager.pyttsx3')
def test_tts_manager_set_voice(mock_pyttsx3):
    # Mock the pyttsx3 engine
    mock_engine = MagicMock()
    mock_pyttsx3.init.return_value = mock_engine
    
    # Create TTSManager instance
    tts_manager = TTSManager()
    
    # Mock voices list
    mock_voice1 = MagicMock()
    mock_voice1.id = "voice1"
    mock_voice1.name = "Voice 1"
    
    mock_voice2 = MagicMock()
    mock_voice2.id = "voice2"
    mock_voice2.name = "Voice 2"
    
    mock_voices = [mock_voice1, mock_voice2]
    mock_engine.getProperty.return_value = mock_voices
    
    # Test set_voice method
    tts_manager.set_voice("voice2")
    
    # Verify engine method was called with correct voice
    mock_engine.setProperty.assert_called_with('voice', mock_voice2.id)


@patch('src.tts_manager.pyttsx3')
def test_tts_manager_initialization_failure(mock_pyttsx3):
    # Mock pyttsx3.init to raise an exception
    mock_pyttsx3.init.side_effect = Exception("Initialization failed")
    
    # Create TTSManager instance (should not raise)
    tts_manager = TTSManager()
    
    # Verify engine is None
    assert tts_manager.engine is None


@patch('src.tts_manager.pyttsx3')
def test_tts_manager_speak_with_no_engine(mock_pyttsx3):
    # Mock pyttsx3.init to raise an exception
    mock_pyttsx3.init.side_effect = Exception("Initialization failed")
    
    # Create TTSManager instance
    tts_manager = TTSManager()
    
    # Test speak method when engine is None (should not raise)
    tts_manager.speak("This should not raise an exception")