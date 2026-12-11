"""Acceptance test: vera:ready persists on adoption."""

from acceptance_test_helpers import ready_on_adoption


def ready_status() -> str:
    """Return the readiness status that persists after adoption."""
    return ready_on_adoption()


if __name__ == "__main__":
    print(ready_status())
