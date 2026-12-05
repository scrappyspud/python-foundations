import json
import os

from config import WORDS_FILE


def load_words():
    if not os.path.exists(WORDS_FILE):
        return {}
    with open(WORDS_FILE) as f:
        return json.load(f)


def save_words(words):
    with open(WORDS_FILE, "w") as f:
        json.dump(words, f, indent=2)
