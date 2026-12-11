# Python Foundations

Hands-on Python exercises covering file handling, object-oriented programming, error handling, REST API integration, LLM applications and automated testing, built while preparing for AI engineering work.

## What's inside
| File / folder | What it does | Concepts |
|---|---|---|
| `top_players.py` | Reads players from a JSON file, ranks them by score, prints the top 3 and saves them to a new JSON file | File I/O, JSON, sorting with key functions, lambda, enumerate |
| `bank_account.py` | `BankAccount` class with deposits, withdrawals and input validation | Classes, custom exceptions, exception handling, guard clauses |
| `github_profile.py` | Fetches a GitHub user's profile via the GitHub REST API and shows their top 3 repos by stars | REST APIs, `requests`, HTTP status codes, timeouts, network error handling |
| `ask_ai/` | Terminal AI chat app (Gemini API) with conversation memory, switchable personas and saved chat sessions | LLM APIs, conversation history, system prompts, retries with exponential backoff, environment variables, path traversal protection, translating errors at module boundaries, modules and imports, unit tests with mocks |
| `vocab_builder/` | Terminal vocabulary trainer: look up words in a free dictionary API, save them, and quiz yourself with mastery tracking (refactoring exercise on a provided app, see below) | Splitting an app into modules by responsibility, pure logic vs input/output, REST APIs, JSON storage, unit tests |

## Setup
```
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # macOS/Linux
pip install -r requirements.txt
```
The chat app needs a Gemini API key. Copy `.env.example` to `.env` in the repo root and put your key in it (`.env` is gitignored and never committed).

## Run
```
python top_players.py
python bank_account.py
python github_profile.py
```
The two apps run from inside their own folders:
```
cd ask_ai
python main.py
```
```
cd vocab_builder
python main.py
```

## Tests
Run each app's tests separately from the repo root (both apps have modules with the same names, such as `config.py` and `errors.py`, so running them together causes an import clash):
```
python -m pytest ask_ai
python -m pytest vocab_builder
```
- Tests never call the real Gemini or dictionary APIs: the API client is replaced with fakes and `unittest.mock` objects, and `time.sleep` is patched so retry tests run instantly
- Tests that touch files run in pytest's temporary folders, so your real chats and words are never touched
- `ask_ai` tests still need a key in `.env`, because importing the app checks for one at startup (the key is never used by the tests)

## The chat app (`ask_ai/`)

### How it's organised
| Module | Responsibility |
|---|---|
| `main.py` | The chat loop and commands. The only file you run |
| `llm.py` | Talks to the Gemini API: builds messages, retries on busy-server errors, turns API errors into the app's own `LLMError` |
| `storage.py` | Loads personas, saves and loads chat sessions, turns broken chat files into `ChatCorruptedError` |
| `config.py` | Settings: API key loading, model name, folder names |
| `errors.py` | The app's custom exceptions |

`main.py` only ever deals with the app's own errors: it doesn't need to know about JSON parsing errors or Google's API errors.

### Commands
| Command | What it does |
|---|---|
| `/persona <name>` | Switch to a persona from `ask_ai/prompts/` (clears the current conversation) |
| `/personas` | List available personas |
| `/save <name>` | Save the current conversation to `ask_ai/chats/<name>.json` (letters and numbers only) |
| `/load <name>` | Restore a saved conversation and its persona |
| `/reset` | Clear the conversation history |
| `quit` | Auto-save to `ask_ai/chats/autosave.json` and exit (restored on next start) |

Add your own personas by dropping a `.txt` file with a system prompt into `ask_ai/prompts/`. `default.txt` is loaded at startup and must always exist.

### What the tests cover
| Test file | Covers |
|---|---|
| `test_llm.py` | Message building; a 404 from the API becomes `LLMError` (and the right model name is sent); two 503s then success returns the answer with waits of 1 s and 2 s; constant 503s give up after 3 retries with `LLMError` and waits of 1, 2, 4 s |
| `test_storage.py` | Rejecting unsafe chat names (path traversal); save/load round trip; corrupt or wrongly shaped chat files raise `ChatCorruptedError` |

## The vocab builder (`vocab_builder/`)
A refactoring exercise: the original single-file app was provided to me as practice material (I didn't write it). My work was designing the module split, moving the logic into pure, testable functions, and writing the tests.

### How it's organised
| Module | Responsibility |
|---|---|
| `main.py` | The command loop: input, printing, saving. The only file you run |
| `vocab.py` | Pure word logic: validating, adding and removing words |
| `quiz.py` | Pure quiz rules: mastery scores, picking the next word, scoring an answer |
| `lookup.py` | Looks words up in the free [dictionaryapi.dev](https://dictionaryapi.dev/) API (no key needed) |
| `storage.py` | Loads and saves `words.json` |
| `config.py` | Settings: word file, dictionary URL, max word length |
| `errors.py` | The app's custom exceptions |

`vocab.py` and `quiz.py` never touch the keyboard, the screen, the disk or the internet, which is what makes them easy to test.

### Commands
| Command | What it does |
|---|---|
| `add` | Look up a word and save it with its definition |
| `remove` | Remove a saved word |
| `list` | Show your words with their mastery percentage |
| `quiz` | Get shown definitions and guess the word; words you miss come up more often |
| `stats` | Words saved, words practised, average mastery, hardest word |
| `quit` | Exit |

Your words are saved to `words.json` in the folder you run the app from (gitignored).