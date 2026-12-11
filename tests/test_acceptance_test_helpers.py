from acceptance_test_helpers import user_close


def test_user_close():
    assert user_close() == "canceled"
