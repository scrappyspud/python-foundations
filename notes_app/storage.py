import json
import os

from config import NOTES_DIR
from errors import CorruptedNotesError, InvalidNotesNameError, NotesNotAvailableError


def save_notes(notes, name):

    if not name.isalnum():
        raise InvalidNotesNameError("Notes name should be alphanumeric only.")

    os.makedirs(NOTES_DIR, exist_ok=True)

    with open(os.path.join(NOTES_DIR, f"{name}.json"), "w") as f:
        json.dump(notes, f)


def load_notes(name):
    if NOTES_DIR not in os.listdir():
        raise NotesNotAvailableError("No set of notes are available to be retrieved")
    if name + ".json" not in os.listdir(NOTES_DIR):
        raise NotesNotAvailableError("No set of notes with that name is available.")
    try:
        with open(os.path.join(NOTES_DIR, f"{name}.json"), "r") as f:
            notes = json.load(f)
            if not isinstance(notes, list):
                raise CorruptedNotesError("Notes are corrupted. Not a valid list.")

    except json.decoder.JSONDecodeError as e:
        raise CorruptedNotesError("Notes are corrupted.") from e

    return notes
