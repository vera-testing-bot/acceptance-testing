from greet import greet


def test_greet_default():
    assert greet() == "Hello, World!"


def test_greet_named():
    assert greet("Vera") == "Hello, Vera!"
