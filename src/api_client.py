"""
API client module for Jarvis Eyes and Ears.
"""

import requests
import json
import time


class APIClient:
    def __init__(self, base_url="http://localhost:8000", timeout=30):
        self.base_url = base_url
        self.timeout = timeout
        self.session = requests.Session()

    def send_audio(self, audio_data):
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
            print(f"Error sending audio to server: {e}")
            return None

    def send_text(self, text):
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
            print(f"Error sending text to server: {e}")
            return None

    def get_preprogrammed_response(self, query):
        """Get pre-programmed response for common queries."""
        url = f"{self.base_url}/preprogrammed_response"
        params = {'query': query}

        try:
            response = self.session.get(url, params=params, timeout=self.timeout)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error getting pre-programmed response: {e}")
            return None