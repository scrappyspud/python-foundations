from llm import make_message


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
