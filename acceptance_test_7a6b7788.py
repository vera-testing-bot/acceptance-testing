"""Acceptance test: vera:ready is set on adoption."""

from acceptance_test_helpers import ready_on_adoption


def ready_set_on_adoption() -> str:
    """Return the readiness status that is set when a task is adopted."""
    return ready_on_adoption()


if __name__ == "__main__":
    print(ready_set_on_adoption())
