import os
from pathlib import Path

from dotenv import load_dotenv
from errors import KeyNotFoundError

MODEL_NAME = "gemini-3.1-flash-lite"
BASE_DIR = Path(__file__).parent
PROMPTS_DIR = BASE_DIR / "prompts"
CHATS_DIR = BASE_DIR / "chats"

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise KeyNotFoundError("No API key is found.")
