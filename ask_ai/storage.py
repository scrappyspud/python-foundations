import os
import json
from errors import PersonaNotFoundError
from errors import SaveError
from errors import ChatNotFoundError


def load_prompt(name):
    if name + ".txt" not in os.listdir("./prompts"):
        raise PersonaNotFoundError("Persona is not available.")
    with open(f"./prompts/{name}.txt") as f:
        return f.read()


def save_chat(name, persona, history):
    if not name.isalnum():
        raise SaveError(
            "Invalid name format for chat. Only use alphanumeric characters."
        )
    os.makedirs("chats", exist_ok=True)
    chat = {"persona": persona, "history": history}
    with open(f"./chats/{name}.json", mode="w") as f:
        json.dump(chat, f)


def load_chat(name):
    if not os.path.isdir("./chats"):
        raise ChatNotFoundError("No chats have been saved yet.")
    if name + ".json" not in os.listdir("./chats"):
        raise ChatNotFoundError("No chat is saved with the entered name.")
    with open(f"./chats/{name}.json") as f:
        return json.load(f)


def restore_chat(name):
    loaded_chat = load_chat(name)
    return (
        load_prompt(loaded_chat["persona"]),
        loaded_chat["persona"],
        loaded_chat["history"],
    )
