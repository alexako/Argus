#!/usr/bin/env python3
"""
Enhanced main entry point for the Jarvis Eyes and Ears (Argus) application.
"""

import logging
import argparse
import time
from src.audio_capture import AudioCapture
from src.video_capture import VideoCapture
from src.api_client import APIClient
from src.audio_player import AudioPlayer
from src.response_handler import ResponseHandler
from src.config_manager import ConfigManager


def main():
    parser = argparse.ArgumentParser(description="Jarvis Eyes and Ears (Argus)")
    parser.add_argument("--dev", action="store_true", help="Run in development mode")
    args = parser.parse_args()

    # Initialize configuration
    config = ConfigManager()
    
    # Initialize logging
    log_level = config.get("LOGGING", "level", "INFO")
    log_file = config.get("LOGGING", "file", "logs/argus.log")
    
    logging.basicConfig(
        level=getattr(logging, log_level),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler()
        ]
    )
    
    logger = logging.getLogger(__name__)

    logger.info("Starting Argus - Jarvis Eyes and Ears")

    # Initialize components
    audio_capture = AudioCapture()
    video_capture = VideoCapture()
    api_client = APIClient()
    audio_player = AudioPlayer()
    response_handler = ResponseHandler()

    # Start audio capture
    audio_capture.start()

    # Start video capture if enabled
    if config.getboolean("FEATURES", "enable_video_capture", True):
        video_capture.start()

    # Check API connectivity
    if api_client.health_check():
        logger.info("Connected to Jarvis server")
    else:
        logger.warning("Could not connect to Jarvis server. Running in offline mode.")

    # Main loop
    try:
        while True:
            # Check for voice input
            if audio_capture.has_voice_activity():
                logger.info("Voice activity detected")
                
                # Capture audio
                audio_data = audio_capture.capture_audio()
                
                if audio_data:
                    # For now, we'll simulate converting audio to text
                    # In a real implementation, you would use a speech recognition library
                    simulated_text = "What time is it?"
                    logger.info(f"Simulated speech recognition: {simulated_text}")
                    
                    # Get appropriate response
                    response = response_handler.get_response(simulated_text)
                    
                    if response:
                        if response["type"] == "text":
                            # Play text response using TTS
                            audio_player.play_text_response(response["content"])
                        elif response["type"] == "audio":
                            # Play audio response
                            audio_player.play_response(response["content"])
                        else:
                            logger.warning(f"Unknown response type: {response['type']}")
                    else:
                        logger.warning("No response received")

            # Check for motion if enabled
            if config.getboolean("FEATURES", "enable_video_capture", True) and \
               config.getboolean("FEATURES", "enable_motion_detection", True) and \
               video_capture.has_motion():
                logger.info("Motion detected")
                # Capture video clip
                filename = video_capture.capture_clip()
                if filename:
                    logger.info(f"Captured video clip: {filename}")

            # Small delay to prevent excessive CPU usage
            time.sleep(0.1)

    except KeyboardInterrupt:
        logger.info("Shutting down Argus...")
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
    finally:
        # Clean up
        audio_capture.stop()
        if config.getboolean("FEATURES", "enable_video_capture", True):
            video_capture.stop()


if __name__ == "__main__":
    main()
