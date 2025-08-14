"""
Unit tests for the response handler module.
"""

import pytest
from unittest.mock import patch, MagicMock
from src.response_handler import ResponseHandler


@pytest.fixture
def response_handler():
    return ResponseHandler()


def test_get_time_response(response_handler):
    with patch('src.response_handler.datetime') as mock_datetime:
        # Mock the datetime to return a fixed value
        mock_datetime.datetime.now.return_value.strftime.return_value = "10:30 AM"
        
        # Test the method
        result = response_handler.get_response("time")
        
        # Verify the result
        assert result["type"] == "text"
        assert "10:30 AM" in result["content"]


def test_get_date_response(response_handler):
    with patch('src.response_handler.datetime') as mock_datetime:
        # Mock the datetime to return a fixed value
        mock_datetime.datetime.now.return_value.strftime.return_value = "Monday, January 01, 2023"
        
        # Test the method
        result = response_handler.get_response("date")
        
        # Verify the result
        assert result["type"] == "text"
        assert "Monday, January 01, 2023" in result["content"]


def test_get_joke_response(response_handler):
    # Test the method
    result = response_handler.get_response("joke")
    
    # Verify the result
    assert result["type"] == "text"
    assert len(result["content"]) > 0  # Should have some content


def test_get_greeting_response(response_handler):
    # Test the method
    result = response_handler.get_response("hello")
    
    # Verify the result
    assert result["type"] == "text"
    assert len(result["content"]) > 0  # Should have some content


def test_get_goodbye_response(response_handler):
    # Test the method
    result = response_handler.get_response("goodbye")
    
    # Verify the result
    assert result["type"] == "text"
    assert len(result["content"]) > 0  # Should have some content


def test_get_name_response(response_handler):
    # Test the method
    result = response_handler.get_response("name")
    
    # Verify the result
    assert result["type"] == "text"
    assert "Jarvis" in result["content"]


def test_get_capabilities_response(response_handler):
    # Test the method
    result = response_handler.get_response("what can you do")
    
    # Verify the result
    assert result["type"] == "text"
    assert len(result["content"]) > 0  # Should have some content


def test_get_help_response(response_handler):
    # Test the method
    result = response_handler.get_response("help")
    
    # Verify the result
    assert result["type"] == "text"
    assert len(result["content"]) > 0  # Should have some content


@patch('src.response_handler.APIClient')
def test_get_api_response_success(mock_api_client_class, response_handler):
    # Mock the API client and its methods
    mock_api_client = MagicMock()
    mock_api_client_class.return_value = mock_api_client
    mock_api_client.get_preprogrammed_response.return_value = None
    mock_api_client.send_text.return_value = {"type": "text", "content": "API response"}
    
    # Test the method
    result = response_handler.get_response("complex query")
    
    # Verify the result
    assert result == {"type": "text", "content": "API response"}
    mock_api_client.get_preprogrammed_response.assert_called_once_with("complex query")
    mock_api_client.send_text.assert_called_once_with("complex query")


@patch('src.response_handler.APIClient')
def test_get_api_response_failure(mock_api_client_class, response_handler):
    # Mock the API client and its methods to simulate failure
    mock_api_client = MagicMock()
    mock_api_client_class.return_value = mock_api_client
    mock_api_client.get_preprogrammed_response.return_value = None
    mock_api_client.send_text.return_value = None
    
    # Test the method
    result = response_handler.get_response("complex query")
    
    # Verify the result
    assert result is not None
    assert result["type"] == "text"
    assert "didn't understand" in result["content"]