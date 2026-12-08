import json
import os

from config import CHATS_DIR, PROMPTS_DIR
from errors import (
    ChatCorruptedError,
    ChatNotFoundError,
    PersonaNotFoundError,
    SaveError,
)


def load_prompt(name):
    if name + ".txt" not in os.listdir(PROMPTS_DIR):
        raise PersonaNotFoundError("Persona is not available.")
    with open(os.path.join(PROMPTS_DIR, name + ".txt")) as f:
        return f.read()


def save_chat(name, persona, history):
    if not name.isalnum():
        raise SaveError(
            "Invalid name format for chat. Only use alphanumeric characters."
        )
    os.makedirs(CHATS_DIR, exist_ok=True)
    chat = {"persona": persona, "history": history}
    with open(os.path.join(CHATS_DIR, name + ".json"), mode="w") as f:
        json.dump(chat, f)


def load_chat(name):
    if not os.path.isdir(CHATS_DIR):
        raise ChatNotFoundError("No chats have been saved yet.")
    if name + ".json" not in os.listdir(CHATS_DIR):
        raise ChatNotFoundError("No chat is saved with the entered name.")
    with open(os.path.join(CHATS_DIR, name + ".json")) as f:
        return json.load(f)


def restore_chat(name):
    try:
        loaded_chat = load_chat(name)
        chat_internals = (
            load_prompt(loaded_chat["persona"]),
            loaded_chat["persona"],
            loaded_chat["history"],
        )
        return chat_internals
    except (KeyError, json.JSONDecodeError, TypeError) as e:
        raise ChatCorruptedError("Saved chat is corrupted.") from e
