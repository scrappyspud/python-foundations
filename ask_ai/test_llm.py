from llm import make_message


def test_make_message_builds_user_message():
    result = make_message("user", "hello")
    assert result == {"role": "user", "parts": [{"text": "hello"}]}
