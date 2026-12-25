from errors import CorruptedNotesError, InvalidNotesNameError, NotesNotAvailableError
from notebook import Notebook
from storage import load_notes, save_notes

if __name__ == "__main__":
    notebook = Notebook()
    while True:
        user_input = input("> ")
        input_components = user_input.lower().strip().split()
        if len(input_components) == 0:
            print("Input can't be empty.")
            continue
        if input_components[0] == "/find":
            if len(input_components) != 2:
                print("format should be /find <word_name>")
            else:
                finds = notebook.find(input_components[1])
                if not finds:
                    print("No matching notes")
                else:
                    for num, note in enumerate(finds, start=1):
                        print(f"Note {num}: {note.text}")

        elif input_components[0] == "/list":
            if not notebook:
                print("No notes found.")
            else:
                for num, note in enumerate(notebook, start=1):
                    print(f"Note {num}: {note.text}")
        elif input_components[0] == "/save":
            if len(input_components) != 2:
                print("format should be /save <note_name>")
            else:
                try:
                    save_notes(list(notebook), input_components[1])
                    print("Saving successful.")
                except InvalidNotesNameError as e:
                    print(e)
        elif input_components[0] == "/load":
            if len(input_components) != 2:
                print("format should be /load <note_name>")
            else:
                try:
                    notebook = Notebook(load_notes(input_components[1]))
                    print("Loading successful.")
                except (NotesNotAvailableError, CorruptedNotesError) as e:
                    print(e)
        elif input_components[0] == "/quit":
            break
        else:
            notebook.add(user_input)
