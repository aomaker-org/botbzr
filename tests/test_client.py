import pytest
import responses
import requests
from src.client import BotClient

@pytest.fixture
def client():
    return BotClient("http://fake-bot-url.com")

@responses.activate
def test_get_status_success(client):
    responses.add(
        responses.GET,
        "http://fake-bot-url.com/status",
        json={"status": "online", "version": "1.0.0"},
        status=200
    )

    status = client.get_status()
    assert status == {"status": "online", "version": "1.0.0"}

@responses.activate
def test_get_status_error(client):
    responses.add(
        responses.GET,
        "http://fake-bot-url.com/status",
        status=500
    )

    with pytest.raises(requests.exceptions.HTTPError):
        client.get_status()

@responses.activate
def test_send_message_success(client):
    responses.add(
        responses.POST,
        "http://fake-bot-url.com/chat",
        json={"response": "Hello there!"},
        status=200
    )

    response = client.send_message("Hi")
    assert response == {"response": "Hello there!"}

    # Check that the request was made correctly
    assert len(responses.calls) == 1
    assert responses.calls[0].request.body == b'{"message": "Hi"}'

@responses.activate
def test_send_message_error(client):
    responses.add(
        responses.POST,
        "http://fake-bot-url.com/chat",
        status=400
    )

    with pytest.raises(requests.exceptions.HTTPError):
        client.send_message("Bad request")


@responses.activate
def test_timeout_error(client):
    responses.add(
        responses.GET,
        "http://fake-bot-url.com/status",
        body=requests.exceptions.Timeout()
    )

    with pytest.raises(requests.exceptions.Timeout):
        client.get_status()
