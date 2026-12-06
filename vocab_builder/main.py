from errors import InvalidWordError, LookupFailedError, WordNotFoundError
from quiz_handler import mastery, run_quiz
from storage import load_words, save_words
from word_handler import add_word, remove_word, validate_word
from lookup import lookup_word


def show_stats(words):
    if not words:
        print("No words yet.")
        return
    attempted = {w: s for w, s in words.items() if s["attempts"] > 0}
    print(f"Words saved: {len(words)}")
    print(f"Words practised: {len(attempted)}")
    if attempted:
        average = sum(mastery(s) for s in attempted.values()) / len(attempted)
        hardest = min(attempted, key=lambda w: mastery(attempted[w]))
        print(f"Average mastery: {average:.0f}%")
        print(f"Hardest word: {hardest} ({mastery(attempted[hardest]):.0f}%)")


def list_words(words):
    if not words:
        print("No words yet.")
        return
    for word in sorted(words):
        print(f"{word:<15} {mastery(words[word]):>5.0f}%  {words[word]['definition']}")


if __name__ == "__main__":
    words = load_words()
    print("Vocab builder. Commands: add, remove, list, quiz, stats, quit")
    while True:
        command = input("> ").strip().lower()
        if command == "quit":
            break
        elif command == "add":
            word = input("Word: ")
            try:
                word = validate_word(words, word)
                print(f"Looking up {word}")
                info = lookup_word(word)
                add_word(words, word, info)
                save_words(words)
                print(
                    f"Added '{word}' ({info['part_of_speech']}): {info['definition']}"
                )
            except (InvalidWordError, LookupFailedError, WordNotFoundError) as e:
                print(e)
        elif command == "remove":
            try:
                word = remove_word(words, input("Word to remove: "))
                save_words(words)
                print(f"Removed '{word}'.")
            except InvalidWordError as e:
                print(e)

        elif command == "list":
            list_words(words)
        elif command == "quiz":
            try:
                rounds = int(input("How many rounds? "))
            except ValueError:
                print("Please enter a number.")
                continue
            if rounds < 1:
                print("At least one round, please.")
                continue
            run_quiz(words, rounds)
        elif command == "stats":
            show_stats(words)
        else:
            print("Unknown command.")
