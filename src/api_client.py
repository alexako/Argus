"""
Enhanced API client module for Jarvis Eyes and Ears.
"""

import requests
import json
import time
import logging
from typing import Optional, Dict, Any


class APIClient:
    def __init__(self, base_url="http://localhost:8000", timeout=30):
        self.base_url = base_url
        self.timeout = timeout
        self.session = requests.Session()
        self.logger = logging.getLogger(__name__)

    def send_audio(self, audio_data: bytes) -> Optional[bytes]:
        """Send audio data to Jarvis server for processing."""
        url = f"{self.base_url}/process_audio"
        headers = {'Content-Type': 'application/octet-stream'}

        try:
            response = self.session.post(
                url,
                data=audio_data,
                headers=headers,
                timeout=self.timeout
            )
            response.raise_for_status()
            return response.content
        except requests.exceptions.RequestException as e:
            self.logger.error(f"Error sending audio to server: {e}")
            return None

    def send_text(self, text: str) -> Optional[Dict[str, Any]]:
        """Send text query to Jarvis server for processing."""
        url = f"{self.base_url}/process_text"
        headers = {'Content-Type': 'application/json'}
        data = {'text': text}

        try:
            response = self.session.post(
                url,
                data=json.dumps(data),
                headers=headers,
                timeout=self.timeout
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            self.logger.error(f"Error sending text to server: {e}")
            return None

    def get_preprogrammed_response(self, query: str) -> Optional[Dict[str, Any]]:
        """Get pre-programmed response for common queries."""
        url = f"{self.base_url}/preprogrammed_response"
        params = {'query': query}

        try:
            response = self.session.get(url, params=params, timeout=self.timeout)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            self.logger.error(f"Error getting pre-programmed response: {e}")
            return None

    def health_check(self) -> bool:
        """Check if the Jarvis server is reachable."""
        url = f"{self.base_url}/health"
        
        try:
            response = self.session.get(url, timeout=5)
            return response.status_code == 200
        except requests.exceptions.RequestException:
            return False