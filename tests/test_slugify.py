from slugify import slugify


def test_basic_slug():
    assert slugify("Hello World") == "hello-world"


def test_punctuation_runs_collapse():
    assert slugify("a, b -- c!") == "a-b-c"


def test_empty_and_punctuation_only_input():
    assert slugify("") == ""
    assert slugify("---!!!") == ""


def test_uppercase_input():
    assert slugify("Hello, World!") == "hello-world"
