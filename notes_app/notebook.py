from collections.abc import Iterator

from note import Note


class Notebook:
    def __init__(self, notes: list[Note] | None = None) -> None:
        self._notes = list(notes) if notes is not None else []

    def add(self, text: str) -> None:
        self._notes.append(Note(text))

    def __len__(self) -> int:
        return len(self._notes)

    def __iter__(self) -> Iterator[Note]:
        return iter(self._notes)

    def find(self, word: str) -> list[Note]:
        return [note for note in self._notes if word.lower() in note.text.lower()]
