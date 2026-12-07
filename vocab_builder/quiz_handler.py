import random


def mastery(stats):
    if stats["attempts"] == 0:
        return 0.0
    return stats["correct"] / stats["attempts"] * 100


def pick_quiz_word(words):
    # Words you get wrong more often come up more often.
    weights = [101 - mastery(stats) for stats in words.values()]
    return random.choices(list(words), weights=weights)[0]


def record_answer(stats, word, guess):
    guess = guess.strip().lower()
    stats["attempts"] += 1
    if guess == word:
        stats["correct"] += 1
        return True
    return False
