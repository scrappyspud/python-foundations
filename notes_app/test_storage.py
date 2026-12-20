import json
import os
from pathlib import Path

import pytest
from config import NOTES_DIR
from errors import CorruptedNotesError, InvalidNotesNameError, NotesNotAvailableError
from note import Note
from storage import load_notes, save_notes


@pytest.fixture(autouse=True)
def use_temp_folder(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.chdir(tmp_path)


def test_storage_saves_and_loads_successfully() -> None:
    notes: list[Note] = [
        Note("hello", 1797066871.273939),
        Note("whats up", 1797066872.4748755),
    ]
    notes_name = "test1"
    save_notes(
        notes,
        notes_name,
    )
    for i in range(2):
        assert load_notes(notes_name)[i].text == notes[i].text
        assert load_notes(notes_name)[i].timestamp == notes[i].timestamp


def test_storage_bad_save_name_raises_InvalidNotesNameError() -> None:
    with pytest.raises(InvalidNotesNameError):
        save_notes([], "..")


def test_storage_missing_notes_raises_NotesNotAvailableError() -> None:
    with pytest.raises(NotesNotAvailableError):
        load_notes("falcon")


def test_storage_corrupted_notes_raises_CorruptedNotesError() -> None:
    os.makedirs(NOTES_DIR, exist_ok=True)
    with open(os.path.join(NOTES_DIR, "sample.json"), "w") as f:
        f.write("im not a json definitely")

    with pytest.raises(CorruptedNotesError):
        load_notes("sample")


def test_storage_valid_json_but_is_not_list_raises_CorruptedNotesError() -> None:
    os.makedirs(NOTES_DIR, exist_ok=True)
    sample_json = {"test1": "Hi", "test2": "bye"}
    with open(os.path.join(NOTES_DIR, "sample.json"), "w") as f:
        json.dump(sample_json, f)

    with pytest.raises(CorruptedNotesError):
        load_notes("sample")


def test_storage_valid_list_but_not_dict() -> None:
    os.makedirs(NOTES_DIR, exist_ok=True)
    sample_json = ["Lol"]
    with open(os.path.join(NOTES_DIR, "sample.json"), "w") as f:
        json.dump(sample_json, f)

    with pytest.raises(CorruptedNotesError):
        load_notes("sample")


def test_storage_note_missing_timestamp_raises_CorruptedNotesError() -> None:
    os.makedirs(NOTES_DIR, exist_ok=True)
    sample_json = [{"note": "hi"}]
    with open(os.path.join(NOTES_DIR, "sample.json"), "w") as f:
        json.dump(sample_json, f)
    with pytest.raises(CorruptedNotesError):
        load_notes("sample")
