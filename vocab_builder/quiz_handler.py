import random

from storage import save_words


def mastery(stats):
    if stats["attempts"] == 0:
        return 0.0
    return stats["correct"] / stats["attempts"] * 100


def pick_quiz_word(words):
    # Words you get wrong more often come up more often.
    weights = [101 - mastery(stats) for stats in words.values()]
    return random.choices(list(words), weights=weights)[0]


def run_quiz(words, rounds):
    if not words:
        print("Add some words first.")
        return
    score = 0
    for _ in range(rounds):
        word = pick_quiz_word(words)
        stats = words[word]
        print(f"\n({stats['part_of_speech']}) {stats['definition']}")
        guess = input("Which word is this? ").strip().lower()
        stats["attempts"] += 1
        if guess == word:
            stats["correct"] += 1
            score += 1
            print("Correct!")
        else:
            print(f"Not quite, it was '{word}'.")
    save_words(words)
    print(f"\nYou scored {score}/{rounds}.")
