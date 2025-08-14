"""
Unit tests for the API client module.
"""

import pytest
import requests
import responses
from src.api_client import APIClient


@pytest.fixture
def api_client():
    return APIClient(base_url="http://test-server:8000")


@responses.activate
def test_send_audio_success(api_client):
    # Mock the API response
    responses.add(
        responses.POST,
        "http://test-server:8000/process_audio",
        body=b"audio response data",
        status=200,
        content_type="application/octet-stream"
    )
    
    # Test the method
    audio_data = b"test audio data"
    result = api_client.send_audio(audio_data)
    
    # Verify the result
    assert result == b"audio response data"
    assert len(responses.calls) == 1
    assert responses.calls[0].request.url == "http://test-server:8000/process_audio"


@responses.activate
def test_send_audio_failure(api_client):
    # Mock a failed API response
    responses.add(
        responses.POST,
        "http://test-server:8000/process_audio",
        status=500
    )
    
    # Test the method
    audio_data = b"test audio data"
    result = api_client.send_audio(audio_data)
    
    # Verify the result
    assert result is None


@responses.activate
def test_send_text_success(api_client):
    # Mock the API response
    responses.add(
        responses.POST,
        "http://test-server:8000/process_text",
        json={"response": "test response"},
        status=200,
        content_type="application/json"
    )
    
    # Test the method
    result = api_client.send_text("test query")
    
    # Verify the result
    assert result == {"response": "test response"}
    assert len(responses.calls) == 1
    assert responses.calls[0].request.url == "http://test-server:8000/process_text"


@responses.activate
def test_get_preprogrammed_response_success(api_client):
    # Mock the API response
    responses.add(
        responses.GET,
        "http://test-server:8000/preprogrammed_response",
        json={"type": "text", "content": "Preprogrammed response"},
        status=200,
        content_type="application/json"
    )
    
    # Test the method
    result = api_client.get_preprogrammed_response("time")
    
    # Verify the result
    assert result == {"type": "text", "content": "Preprogrammed response"}
    assert len(responses.calls) == 1
    assert "query=time" in responses.calls[0].request.url


@responses.activate
def test_health_check_success(api_client):
    # Mock the API response
    responses.add(
        responses.GET,
        "http://test-server:8000/health",
        status=200
    )
    
    # Test the method
    result = api_client.health_check()
    
    # Verify the result
    assert result is True


@responses.activate
def test_health_check_failure(api_client):
    # Mock a connection error
    responses.add(
        responses.GET,
        "http://test-server:8000/health",
        body=requests.ConnectionError()
    )
    
    # Test the method
    result = api_client.health_check()
    
    # Verify the result
    assert result is False