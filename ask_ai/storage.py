import json

from config import CHATS_DIR, PROMPTS_DIR
from errors import (
    ChatCorruptedError,
    ChatNotFoundError,
    PersonaNotFoundError,
    SaveError,
)


def load_prompt(name):
    available_prompts = {path.name for path in PROMPTS_DIR.glob("*.txt")}
    if f"{name}.txt" not in available_prompts:
        raise PersonaNotFoundError("Persona is not available.")
    prompt_path = PROMPTS_DIR / f"{name}.txt"
    return prompt_path.read_text(encoding="utf-8")


def save_chat(name, persona, history):
    if not name.isalnum():
        raise SaveError(
            "Invalid name format for chat. Only use alphanumeric characters."
        )
    CHATS_DIR.mkdir(exist_ok=True)
    chat_path = CHATS_DIR / f"{name}.json"
    chat = {"persona": persona, "history": history}
    json_chat = json.dumps(chat)
    chat_path.write_text(json_chat, encoding="utf-8")


def load_chat(name):
    if not CHATS_DIR.is_dir():
        raise ChatNotFoundError("No chats have been saved yet.")
    available_chats = {path.name for path in CHATS_DIR.glob("*.json")}
    if name + ".json" not in available_chats:
        raise ChatNotFoundError("No chat is saved with the entered name.")
    chat_path = CHATS_DIR / f"{name}.json"
    return json.loads(chat_path.read_text(encoding="utf-8"))


def restore_chat(name):
    try:
        loaded_chat = load_chat(name)
        persona = loaded_chat["persona"]
        history = loaded_chat["history"]
    except (KeyError, json.JSONDecodeError, TypeError) as e:
        raise ChatCorruptedError("Saved chat is corrupted.") from e
    return (load_prompt(persona), persona, history)
