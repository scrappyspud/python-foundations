import json
from pathlib import Path

import pytest
import storage
from errors import ChatCorruptedError, ChatNotFoundError, SaveError
from storage import load_chat, load_prompt, restore_chat, save_chat


@pytest.fixture(autouse=True)
def chats_dir(tmp_path, monkeypatch):
    folder = tmp_path / "chats"
    monkeypatch.setattr(storage, "CHATS_DIR", folder)
    return folder


def test_save_chat_rejects_path_traversal():
    with pytest.raises(SaveError):
        save_chat("../evil", "default", [])


def test_save_chat_rejects_invalid_name():
    with pytest.raises(SaveError):
        save_chat("!(@*!)fsf", "default", [])


def test_save_chat_rejects_home_traversal():
    with pytest.raises(SaveError):
        save_chat("../../~/", "default", [])


def test_load_chat_rejects_path_traversal(chats_dir: Path):
    chats_dir.mkdir()
    with pytest.raises(ChatNotFoundError):
        load_chat("../")


def test_save_then_load_returns_same_chat():
    history = [{"role": "user", "parts": [{"text": "hi"}]}]
    save_chat("test1", "default", history)
    assert load_chat("test1") == {"persona": "default", "history": history}


def test_restore_chat_raises_corrupt_error(chats_dir: Path):
    file_name = "corrupted_file"
    chats_dir.mkdir()
    file_path = chats_dir / f"{file_name}.json"
    file_path.write_text("definitely not a json")
    with pytest.raises(ChatCorruptedError):
        restore_chat(file_name)


def test_restore_chat_raises_corrupt_error_on_empty_list_json(chats_dir: Path):
    file_name = "corrupted_file"
    chats_dir.mkdir()
    file_path = chats_dir / f"{file_name}.json"
    empty_list_json = json.dumps([])
    file_path.write_text(empty_list_json)
    with pytest.raises(ChatCorruptedError):
        restore_chat(file_name)


def test_load_prompt_works_from_any_working_directory(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    prompt_name = "default"
    assert (
        load_prompt(prompt_name)
        == "You are a helpful, friendly LLM who's honest and like a guy in the chair for me. "
    )
