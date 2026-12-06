import pytest
from errors import InvalidWordError
from word_handler import add_word, validate_word


@pytest.fixture(autouse=True)
def run_in_temp_folder(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)


def test_validate_word_rejects_duplicates():
    with pytest.raises(InvalidWordError):
        validate_word({"cat": {}}, "cat")


def test_validate_word_rejects_long_words():
    with pytest.raises(InvalidWordError):
        validate_word(
            {"cat": {}},
            "supercalifragilisticexpialidocius",
        )


def test_validate_word_rejects_non_letter_only_words():
    with pytest.raises(InvalidWordError):
        validate_word({"cat": {}}, "!kachow95")


def test_add_word_stores_with_zero_values():
    words = {}
    info = {
        "part_of_speech": "noun",
        "definition": "The steep side of a mountain etc.; a slope or acclivity.",
    }
    add_word(words, "steep", info)
    assert words["steep"] == {
        "part_of_speech": info["part_of_speech"],
        "definition": info["definition"],
        "correct": 0,
        "attempts": 0,
    }


def test_validate_word_returns_cleaned_word():
    assert "spite" == validate_word({}, " Spite  ")
