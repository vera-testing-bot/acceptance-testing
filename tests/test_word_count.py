from src.word_count import count_words


def test_count_words_multiple():
    assert count_words("hello world foo bar") == 4


def test_count_words_empty():
    assert count_words("") == 0


def test_count_words_none():
    assert count_words(None) == 0
