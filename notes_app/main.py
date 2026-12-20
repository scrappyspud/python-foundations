import time

from errors import CorruptedNotesError, InvalidNotesNameError, NotesNotAvailableError
from note import Note
from storage import load_notes, save_notes


def make_note(text: str) -> Note:
    return Note(timestamp=time.time(), text=text)


if __name__ == "__main__":
    notes: list[Note] = []
    while True:
        user_input = input("> ")
        input_components = user_input.lower().strip().split()
        if len(input_components) == 0:
            print("Input can't be empty.")
            continue

        if input_components[0] == "/list":
            for num, note in enumerate(notes, start=1):
                print(f"Note {num}: {note.text}")
        elif input_components[0] == "/save":
            if len(input_components) != 2:
                print("format should be /save <note_name>")
            else:
                try:
                    save_notes(notes, input_components[1])
                    print("Saving successful.")
                except InvalidNotesNameError as e:
                    print(e)
        elif input_components[0] == "/load":
            if len(input_components) != 2:
                print("format should be /load <note_name>")
            else:
                try:
                    notes = load_notes(input_components[1])
                    print("Loading successful.")
                except (NotesNotAvailableError, CorruptedNotesError) as e:
                    print(e)
        elif input_components[0] == "/quit":
            break
        else:
            note = make_note(user_input)
            notes.append(note)
