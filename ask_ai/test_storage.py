import json
import os

import pytest
from config import CHATS_DIR
from errors import ChatCorruptedError, ChatNotFoundError, SaveError
from storage import load_chat, restore_chat, save_chat


@pytest.fixture(autouse=True)
def run_in_temp_folder(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)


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


def test_save_then_load_returns_same_chat():
    history = [{"role": "user", "parts": [{"text": "hi"}]}]
    save_chat("test1", "default", history)
    assert load_chat("test1") == {"persona": "default", "history": history}


def test_restore_chat_raises_corrupt_error():
    file_name = "corrupted_file"
    os.makedirs(CHATS_DIR, exist_ok=True)
    with open(os.path.join(CHATS_DIR, f"{file_name}.json"), "w") as f:
        f.write("definitely not a json")
    with pytest.raises(ChatCorruptedError):
        restore_chat(file_name)


def test_restore_chat_raises_corrupt_error_on_empty_list_json():
    file_name = "corrupted_file"
    os.makedirs(CHATS_DIR, exist_ok=True)
    with open(os.path.join(CHATS_DIR, f"{file_name}.json"), "w") as f:
        json.dump([], f)
    with pytest.raises(ChatCorruptedError):
        restore_chat(file_name)
