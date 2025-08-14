#!/usr/bin/env python3
"""
Simple test script for the TTS functionality in Argus.
"""

import sys
import os
import logging

# Add the src directory to the path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from src.tts_manager import TTSManager


def main():
    # Set up logging
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)
    
    logger.info("Testing TTS functionality for Argus")
    
    # Create TTS manager
    tts = TTSManager()
    
    # Test phrases
    test_phrases = [
        "Hello, this is Argus, the eyes and ears of Jarvis.",
        "The current time is 10:30 AM.",
        "I am running on a Raspberry Pi.",
        "I can convert text to speech using lightweight libraries.",
        "This is a test of the text-to-speech functionality."
    ]
    
    # Speak each phrase
    for i, phrase in enumerate(test_phrases, 1):
        print(f"Speaking phrase {i}: {phrase}")
        tts.speak(phrase)
        input("Press Enter to continue to the next phrase...")
    
    print("TTS test completed.")


if __name__ == "__main__":
    main()