import pytest
from errors import ChatNotFoundError, SaveError
from storage import load_chat, save_chat


def test_save_chat_rejects_path_traversal():
    with pytest.raises(SaveError):
        save_chat("../evil", "default", [])


def test_save_chat_rejects_invalid_name():
    with pytest.raises(SaveError):
        save_chat("!(@*!)fsf", "default", [])


def test_save_chat_rejects_home_traversal():
    with pytest.raises(SaveError):
        save_chat("../../~/", "default", [])


def test_load_chat_rejects_path_traversal():
    with pytest.raises(ChatNotFoundError):
        load_chat("../")
