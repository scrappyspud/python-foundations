import requests
from config import DICTIONARY_URL
from errors import LookupFailedError, WordNotFoundError


def lookup_word(word):
    try:
        response = requests.get(f"{DICTIONARY_URL}{word}", timeout=10)
    except requests.exceptions.RequestException:
        raise LookupFailedError("Could not reach the dictionary service.")
    if response.status_code == 404:
        raise WordNotFoundError(f"No definition found for '{word}'.")
    if response.status_code != 200:
        raise LookupFailedError(f"Dictionary service error ({response.status_code}).")
    entry = response.json()[0]
    meaning = entry["meanings"][0]
    return {
        "part_of_speech": meaning["partOfSpeech"],
        "definition": meaning["definitions"][0]["definition"],
    }
