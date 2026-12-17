import os

from config import PROMPTS_DIR
from errors import (
    ChatCorruptedError,
    ChatNotFoundError,
    LLMError,
    PersonaNotFoundError,
    SaveError,
)
from llm import ask, count_tokens, make_message
from storage import load_prompt, restore_chat, save_chat

history = []

if __name__ == "__main__":
    system_prompt = load_prompt("default")
    current_persona = "default"
    try:
        system_prompt, current_persona, history = restore_chat("autosave")
        print("Last chat loaded successfully")
    except ChatCorruptedError:
        print("Corrupted autosaved chat. Starting a fresh conversation.")
    except ChatNotFoundError:
        print("No autosaved chat found. Starting a fresh conversation.")
    except PersonaNotFoundError:
        print(
            "Persona not available from the autosaved chat. Starting a fresh conversation."
        )

    while True:
        user_input = input("Enter a question... ").strip()
        if not user_input:
            print("Please enter a question.")
        else:
            parts = user_input.split()
            if user_input.lower() == "quit":
                try:
                    save_chat("autosave", current_persona, history)
                    print("Chat saved successfully.")
                except SaveError as e:
                    print(e)
                break
            elif user_input.lower() == "/reset":
                history.clear()
                print("History has been reset.")
            elif parts[0] == "/persona":
                if len(parts) != 2:
                    print("Need one type of persona (/persona <name>)")
                else:
                    persona = parts[1].lower()
                    try:
                        system_prompt = load_prompt(persona)
                        history.clear()
                        current_persona = persona
                        print("Persona loaded successfully.")
                    except PersonaNotFoundError:
                        print(
                            "Entered persona is not available.\nTo check available personas, use '/personas'"
                        )
            elif parts[0] == "/personas":
                personas = sorted(
                    persona.partition(".")[0]
                    for persona in os.listdir(PROMPTS_DIR)
                    if persona.endswith(".txt")
                )
                for persona in personas:
                    print(persona)
            elif parts[0] == "/save":
                if len(parts) != 2:
                    print("Enter name for the saved chat (/save <name>)")
                else:
                    save_name = parts[1].lower()
                    try:
                        save_chat(save_name, current_persona, history)
                        print("Chat saved successfully.")
                    except SaveError as e:
                        print(e)
            elif parts[0] == "/load":
                if len(parts) != 2:
                    print("Enter name for the chat to be loaded (/load <name>)")
                else:
                    load_name = parts[1].lower()
                    try:
                        system_prompt, current_persona, history = restore_chat(
                            load_name
                        )
                        print("Chat loaded successfully")
                    except ChatCorruptedError:
                        print("Saved chat is corrupted. Could not load it.")
                    except (
                        ChatNotFoundError,
                        PersonaNotFoundError,
                    ) as e:
                        print(e)

            else:
                history.append(make_message("user", user_input))
                try:
                    token_count = count_tokens(history)
                    print(f"This request: {token_count} input tokens")
                except LLMError as e:
                    print(e)
                try:
                    response = ask(history, system_prompt)
                    print(response)
                    history.append(make_message("model", response))
                    print(f"Number of messages in history: {len(history)}")
                except LLMError as e:
                    print(e)
                    history.pop()
