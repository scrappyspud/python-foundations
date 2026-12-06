from config import MAX_WORD_LENGTH
from errors import InvalidWordError


def validate_word(words, word):
    word = word.strip().lower()
    if not word.isalpha():
        raise InvalidWordError("Words can only contain letters.")
    if len(word) > MAX_WORD_LENGTH:
        raise InvalidWordError(f"Words can't exceed {MAX_WORD_LENGTH} letters")
    if word in words:
        raise InvalidWordError(f"'{word}' is already in your list.")
    return word


def add_word(words, word, info):
    words[word] = {
        "part_of_speech": info["part_of_speech"],
        "definition": info["definition"],
        "correct": 0,
        "attempts": 0,
    }


def remove_word(words, word):
    word = word.strip().lower()
    if word not in words:
        raise InvalidWordError(f"{word} not in your list.")
    del words[word]
    return word
