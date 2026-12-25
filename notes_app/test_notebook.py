from note import Note
from notebook import Notebook


def test_new_notebook_is_empty() -> None:
    notebook = Notebook()
    assert len(notebook) == 0


def test_notebook_find_returns_empty_list_on_empty_notebook() -> None:
    notebook = Notebook()
    assert notebook.find("milk") == []


def test_notebook_find_returns_matched_list() -> None:
    note1 = Note("shakemilk")
    note2 = Note("cow")
    note3 = Note("ice cream is made up of milk.")
    notebook = Notebook([note1, note2, note3])
    assert notebook.find("milk") == [note1, note3]


def test_notebook_returns_empty_list_on_no_match_found() -> None:
    note1 = Note("shakemilk")
    note2 = Note("cow")
    notebook = Notebook([note1, note2])

    assert notebook.find("potato") == []


def test_notebook_return_matches_irrespective_of_typecases() -> None:
    note1 = Note("Cows give MILK")
    note2 = Note("MilK makes our bones strong.")
    note3 = Note("Potato makes french fries.")
    notebook = Notebook([note1, note2, note3])
    assert notebook.find("milk") == [note1, note2]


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
