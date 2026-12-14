from unittest import mock

import llm
import pytest
from config import MODEL_NAME
from errors import LLMError
from google.genai.errors import APIError
from httpx2 import ConnectError
from llm import ask, count_tokens, make_message


def make_503():
    return APIError(
        503,
        {
            "error": {
                "message": "503 service unavailable!",
                "status": "Service unavailable",
            }
        },
    )


def test_make_message_builds_user_message():
    result = make_message("user", "hello")
    assert result == {"role": "user", "parts": [{"text": "hello"}]}


def test_make_message_builds_model_message():
    text = "Hey whats up \n yooooo \n hfdhfdshfdshfdshfdsfhdsjfhdsjhfdsijfidjfneoinfeoinfeoif\nfnejfnheskjfnsjkfn"
    result = make_message(
        "model",
        text,
    )
    assert result == {
        "role": "model",
        "parts": [{"text": text}],
    }


def test_ask_on_404_APIError_raises_LLMError(monkeypatch):
    mock_client = mock.Mock()
    mock_client.models.generate_content.side_effect = APIError(
        404,
        {
            "error": {
                "message": "I'm a fake, I will throw 404 Not Found!",
                "status": "NOT_FOUND",
            }
        },
    )

    monkeypatch.setattr(llm, "client", mock_client)
    with pytest.raises(LLMError):
        ask([], None)
    mock_client.models.generate_content.assert_called_once()
    assert mock_client.models.generate_content.call_args.kwargs["model"] == MODEL_NAME


def test_ask_two_503s_and_then_success(monkeypatch):
    mock_client = mock.Mock()
    mock_response = mock.Mock()
    time_sleep_mock = mock.Mock()

    mock_response.text = "I don't even know what to say."
    mock_client.models.generate_content.side_effect = [
        make_503(),
        make_503(),
        mock_response,
    ]
    monkeypatch.setattr(llm, "client", mock_client)
    monkeypatch.setattr(llm.time, "sleep", time_sleep_mock)
    assert ask([], None) == "I don't even know what to say."
    assert mock_client.models.generate_content.call_count == 3

    delay_list = []
    for i in time_sleep_mock.call_args_list:
        delay_list.append(i.args[0])

    assert delay_list == [1, 2]

    assert mock_client.models.generate_content.call_args.kwargs["model"] == MODEL_NAME


def test_ask_gives_up_after_retries_and_raises_LLMError(monkeypatch):
    mock_client = mock.Mock()
    time_sleep_mock = mock.Mock()

    error_list = []
    for _ in range(4):
        error_list.append(make_503())
    mock_client.models.generate_content.side_effect = error_list
    monkeypatch.setattr(llm, "client", mock_client)
    monkeypatch.setattr(llm.time, "sleep", time_sleep_mock)

    with pytest.raises(LLMError):
        ask([], None)

    assert mock_client.models.generate_content.call_count == 4

    delay_list = []
    for i in time_sleep_mock.call_args_list:
        delay_list.append(i.args[0])

    assert delay_list == [1, 2, 4]

    assert mock_client.models.generate_content.call_args.kwargs["model"] == MODEL_NAME


def test_count_tokens_raises_LLMError_on_503(monkeypatch):
    mock_client = mock.Mock()
    monkeypatch.setattr(llm, "client", mock_client)
    mock_client.models.count_tokens.side_effect = make_503()
    with pytest.raises(LLMError):
        count_tokens([])


def test_ask_raises_LLMError_when_no_internet(monkeypatch):
    mock_client = mock.Mock()
    monkeypatch.setattr(llm, "client", mock_client)
    mock_client.models.generate_content.side_effect = ConnectError("Connection Error!")
    with pytest.raises(LLMError):
        ask([], None)


def test_count_tokens_raises_LLMError_when_no_internet(monkeypatch):
    mock_client = mock.Mock()
    monkeypatch.setattr(llm, "client", mock_client)
    mock_client.models.count_tokens.side_effect = ConnectError("Connection Error!")
    with pytest.raises(LLMError):
        count_tokens([])
