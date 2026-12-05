import pytest
from errors import InvalidWordError
from word_handler import add_word


@pytest.fixture(autouse=True)
def run_in_temp_folder(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)


def test_add_word_rejects_duplicates():
    with pytest.raises(InvalidWordError):
        add_word({"cat": {}}, "cat")


def test_add_word_rejects_long_words():
    with pytest.raises(InvalidWordError):
        add_word(
            {"cat": {}},
            "supercalifragilisticexpialidocius",
        )


def test_add_word_rejects_non_letter_only_words():
    with pytest.raises(InvalidWordError):
        add_word({"cat": {}}, "!kachow95")
