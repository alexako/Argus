"""
Pre-programmed responses for Jarvis Eyes and Ears.
"""

import re
import logging
from typing import Optional, Dict, Any
from src.api_client import APIClient


class ResponseHandler:
    def __init__(self):
        self.api_client = APIClient()
        self.logger = logging.getLogger(__name__)
        
        # Define pre-programmed responses for common queries
        self.responses = {
            "time": self._get_time_response,
            "date": self._get_date_response,
            "weather": self._get_weather_response,
            "joke": self._get_joke_response,
            "hello": self._get_greeting_response,
            "hi": self._get_greeting_response,
            "hey": self._get_greeting_response,
            "goodbye": self._get_goodbye_response,
            "bye": self._get_goodbye_response,
            "name": self._get_name_response,
            "what.*you.*do": self._get_capabilities_response,
            "help": self._get_help_response,
        }

    def get_response(self, query: str) -> Optional[Dict[str, Any]]:
        """
        Get appropriate response for a given query.
        
        Args:
            query (str): The user's query
            
        Returns:
            dict: Response dictionary with 'type' and 'content' keys, or None if no match
        """
        query = query.lower().strip()
        
        # Check for exact matches first
        if query in self.responses:
            return self.responses[query]()
        
        # Check for pattern matches
        for pattern, handler in self.responses.items():
            if re.match(pattern, query):
                return handler()
        
        # If no pre-programmed response, try to get one from the API
        return self._get_api_response(query)

    def _get_time_response(self) -> Dict[str, Any]:
        """Get current time response."""
        import datetime
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        return {
            "type": "text",
            "content": f"The current time is {current_time}"
        }

    def _get_date_response(self) -> Dict[str, Any]:
        """Get current date response."""
        import datetime
        current_date = datetime.datetime.now().strftime("%A, %B %d, %Y")
        return {
            "type": "text",
            "content": f"Today is {current_date}"
        }

    def _get_weather_response(self) -> Dict[str, Any]:
        """Get weather response."""
        # This would typically integrate with a weather API
        # For now, we'll return a placeholder
        return {
            "type": "text",
            "content": "I'm sorry, but I don't have access to weather information at the moment."
        }

    def _get_joke_response(self) -> Dict[str, Any]:
        """Get a joke response."""
        jokes = [
            "Why don't scientists trust atoms? Because they make up everything!",
            "Why did the scarecrow win an award? Because he was outstanding in his field!",
            "Why don't eggs tell jokes? They'd crack each other up!"
        ]
        
        import random
        joke = random.choice(jokes)
        
        return {
            "type": "text",
            "content": joke
        }

    def _get_greeting_response(self) -> Dict[str, Any]:
        """Get greeting response."""
        greetings = [
            "Hello! How can I assist you today?",
            "Hi there! What can I do for you?",
            "Hey! How can I help you?"
        ]
        
        import random
        greeting = random.choice(greetings)
        
        return {
            "type": "text",
            "content": greeting
        }

    def _get_goodbye_response(self) -> Dict[str, Any]:
        """Get goodbye response."""
        goodbyes = [
            "Goodbye! Have a great day!",
            "See you later!",
            "Take care!"
        ]
        
        import random
        goodbye = random.choice(goodbyes)
        
        return {
            "type": "text",
            "content": goodbye
        }

    def _get_name_response(self) -> Dict[str, Any]:
        """Get name response."""
        return {
            "type": "text",
            "content": "I'm Jarvis, your AI assistant. How can I help you today?"
        }

    def _get_capabilities_response(self) -> Dict[str, Any]:
        """Get capabilities response."""
        return {
            "type": "text",
            "content": "I can help you with various tasks like telling the time, date, sharing jokes, and much more. You can also ask me questions that require more complex processing, which I'll handle through my central server."
        }

    def _get_help_response(self) -> Dict[str, Any]:
        """Get help response."""
        return {
            "type": "text",
            "content": "You can ask me things like 'What time is it?', 'Tell me a joke', 'What's the date?', or just say hello! For more complex queries, I'll connect to my central server for processing."
        }

    def _get_api_response(self, query: str) -> Optional[Dict[str, Any]]:
        """
        Get response from the API for queries that don't match pre-programmed responses.
        
        Args:
            query (str): The user's query
            
        Returns:
            dict: Response dictionary from API, or None if API call fails
        """
        try:
            # Try to get a pre-programmed response from the API first
            api_response = self.api_client.get_preprogrammed_response(query)
            if api_response:
                return api_response
                
            # If that doesn't work, send the text to the API for processing
            api_response = self.api_client.send_text(query)
            if api_response:
                return api_response
                
            # If API calls fail, return a default response
            return {
                "type": "text",
                "content": "I'm sorry, I didn't understand that. Could you please rephrase your question?"
            }
        except Exception as e:
            self.logger.error(f"Error getting API response: {e}")
            return None