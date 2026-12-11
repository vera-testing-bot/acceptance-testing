"""Tests for acceptance_test_be753e31."""

from acceptance_test_be753e31 import ready_set_on_adoption
from acceptance_test_helpers import ready_on_adoption


def test_ready_is_set_on_adoption() -> None:
    """The vera:ready status is set when the task is adopted."""
    assert ready_set_on_adoption() == "ready"


def test_ready_on_adoption_helper() -> None:
    """The shared helper returns the readiness status set on adoption."""
    assert ready_on_adoption() == "ready"
