import llm
import pytest
from errors import LLMError
from google.genai.errors import APIError
from llm import ask, make_message


class LLMModelsFake:
    def generate_content(self, model, contents, config):
        self.model = model
        self.contents = contents
        self.config = config
        raise APIError(
            404,
            {
                "error": {
                    "message": "I'm a fake, I will throw 404 Not Found!",
                    "status": "NOT_FOUND",
                }
            },
        )


class LLMClientFake:
    def __init__(self):
        self.models = LLMModelsFake()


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
    monkeypatch.setattr(llm, "client", LLMClientFake())

    with pytest.raises(LLMError):
        ask([], None)
