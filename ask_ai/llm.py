import time

from config import MODEL_NAME, api_key
from errors import LLMError
from google import genai
from httpx2 import TransportError

client = genai.Client(api_key=api_key)


def make_message(role, message):
    return {"role": role, "parts": [{"text": message}]}


def count_tokens(history):
    try:
        response = client.models.count_tokens(model=MODEL_NAME, contents=history)
    except genai.errors.APIError as e:
        raise LLMError("Couldn't retrieve token count for this request.") from e
    except TransportError as e:
        raise LLMError(
            "Can't reach the AI service. Check your internet connection."
        ) from e

    return response.total_tokens


def ask(history, system_prompt):
    counter = 0
    while True:
        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=history,
                config=genai.types.GenerateContentConfig(
                    system_instruction=system_prompt
                ),
            )
            return response.text
        except genai.errors.APIError as e:
            if counter != 3 and e.code in (429, 500, 503):
                print(f"Server busy, retrying in {2**counter}s")
                time.sleep(2**counter)
                counter += 1
            else:
                raise LLMError(
                    f"The API service is having trouble right now, please try again. Error: {e.message}"
                ) from e
        except TransportError as e:
            raise LLMError(
                "Can't reach the AI service. Check your internet connection."
            ) from e
