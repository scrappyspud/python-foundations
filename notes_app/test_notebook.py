from note import Note
from notebook import Notebook


def test_new_notebook_is_empty() -> None:
    notebook = Notebook()
    assert len(notebook) == 0


def test_add_stores_text_in_notebook() -> None:
    notebook = Notebook()
    text = "Hello there"
    notebook.add(text)
    assert [note.text for note in notebook] == [text]


def test_notebook_has_independent_list() -> None:
    note1 = Note("Hello there")
    note2 = Note("Hungry")
    note3 = Note("No")
    external_list = [note1, note2]

    notebook = Notebook(external_list)
    external_list.append(note3)

    assert len(notebook) == 2
