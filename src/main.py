#!/usr/bin/env python3
"""
Main entry point for the Jarvis Eyes and Ears application.
"""

import logging
import argparse
from src.audio_capture import AudioCapture
from src.video_capture import VideoCapture
from src.api_client import APIClient
from src.audio_player import AudioPlayer


def main():
    parser = argparse.ArgumentParser(description="Jarvis Eyes and Ears")
    parser.add_argument("--dev", action="store_true", help="Run in development mode")
    args = parser.parse_args()

    # Initialize logging
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)

    logger.info("Starting Jarvis Eyes and Ears")

    # Initialize components
    audio_capture = AudioCapture()
    video_capture = VideoCapture()
    api_client = APIClient()
    audio_player = AudioPlayer()

    # Start audio capture
    audio_capture.start()

    # Start video capture
    video_capture.start()

    # Main loop
    try:
        while True:
            # Check for voice input
            if audio_capture.has_voice_activity():
                # Capture audio
                audio_data = audio_capture.capture_audio()

                # Send to Jarvis server
                response = api_client.send_audio(audio_data)

                # Play response
                audio_player.play_response(response)

            # Check for motion
            if video_capture.has_motion():
                # Capture video clip
                video_capture.capture_clip()

    except KeyboardInterrupt:
        logger.info("Shutting down...")
    finally:
        # Clean up
        audio_capture.stop()
        video_capture.stop()


if __name__ == "__main__":
    main()