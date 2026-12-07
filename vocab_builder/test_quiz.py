from quiz_handler import record_answer


def test_record_answer_correct_guess():
    stats = {
        "correct": 0,
        "attempts": 0,
    }
    after_stats = {
        "correct": 1,
        "attempts": 1,
    }
    word = "stats"
    guess = " Stats "
    assert record_answer(stats, word, guess)
    assert stats == after_stats


def test_record_answer_incorrect_guess():
    stats = {
        "correct": 0,
        "attempts": 0,
    }
    after_stats = {
        "correct": 0,
        "attempts": 1,
    }
    word = "stats"
    guess = " Statl "
    assert record_answer(stats, word, guess) is False
    assert stats == after_stats
