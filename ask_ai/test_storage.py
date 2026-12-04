import pytest
from errors import ChatNotFoundError, SaveError
from storage import load_chat, save_chat


def test_save_chat_rejects_path_traversal(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    with pytest.raises(SaveError):
        save_chat("../evil", "default", [])


def test_save_chat_rejects_invalid_name(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    with pytest.raises(SaveError):
        save_chat("!(@*!)fsf", "default", [])


def test_save_chat_rejects_home_traversal(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    with pytest.raises(SaveError):
        save_chat("../../~/", "default", [])


def test_load_chat_rejects_path_traversal(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    with pytest.raises(ChatNotFoundError):
        load_chat("../")


def test_save_then_load_returns_same_chat(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    history = [{"role": "user", "parts": [{"text": "hi"}]}]
    save_chat("test1", "default", history)
    assert load_chat("test1") == {"persona": "default", "history": history}
