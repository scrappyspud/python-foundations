from unittest import mock

import llm
import pytest
from config import MODEL_NAME
from errors import LLMError
from google.genai.errors import APIError
from llm import ask, make_message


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
