import json
import os
from pathlib import Path

import pytest
from config import NOTES_DIR
from errors import CorruptedNotesError, InvalidNotesNameError, NotesNotAvailableError
from storage import Note, load_notes, save_notes


@pytest.fixture(autouse=True)
def use_temp_folder(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.chdir(tmp_path)


def test_storage_saves_and_loads_successfully() -> None:
    notes: list[Note] = [
        {"timestamp": 1797066871.273939, "note": "hello"},
        {"timestamp": 1797066872.4748755, "note": "whats up"},
    ]
    notes_name = "test1"
    save_notes(
        notes,
        notes_name,
    )
    assert load_notes(notes_name) == notes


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
