import json
import os
from typing import Any

from config import NOTES_DIR
from errors import CorruptedNotesError, InvalidNotesNameError, NotesNotAvailableError
from note import Note


def note_to_dict(note: Note) -> dict[str, float | str]:
    return {"timestamp": note.timestamp, "note": note.text}


def dict_to_note(note_dict: Any) -> Note:
    return Note(note_dict["note"], note_dict["timestamp"])


def save_notes(notes: list[Note], name: str) -> None:

    if not name.isalnum():
        raise InvalidNotesNameError("Notes name should be alphanumeric only.")

    os.makedirs(NOTES_DIR, exist_ok=True)

    list_of_note_dicts = [note_to_dict(note) for note in notes]
    to_dump = json.dumps(list_of_note_dicts)

    with open(os.path.join(NOTES_DIR, f"{name}.json"), "w") as f:
        f.write(to_dump)


def load_notes(name: str) -> list[Note]:
    if NOTES_DIR not in os.listdir():
        raise NotesNotAvailableError("No set of notes are available to be retrieved")
    if name + ".json" not in os.listdir(NOTES_DIR):
        raise NotesNotAvailableError("No set of notes with that name is available.")
    try:
        with open(os.path.join(NOTES_DIR, f"{name}.json"), "r") as f:
            notes = json.load(f)
            # isinstance is needed despite type hinting because json.load() returns Any
            if not isinstance(notes, list):
                raise CorruptedNotesError("Notes are corrupted. Not a valid list.")

    except json.decoder.JSONDecodeError as e:
        raise CorruptedNotesError("Notes are corrupted.") from e
    try:
        return [dict_to_note(note) for note in notes]
    except (KeyError, TypeError) as e:
        raise CorruptedNotesError(
            "Invalid dictionary type in conversion from dictionary to notes."
        ) from e
