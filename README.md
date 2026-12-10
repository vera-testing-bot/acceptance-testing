# skipped_precommit fixture

This repo exists to make `pre-commit` itself un-runnable, not merely failing.
The `unrunnable-hook` entry names a binary
(`vera-fixture-binary-that-does-not-exist-8596`) that is not installed
anywhere, so `pre-commit run` cannot execute the hook at all.

Acceptance tests (`tests/acceptance/test_failed_state_spec.py`,
`tests/acceptance/test_lifecycle_recovery_retry.py`) rely on this to drive a
real implement job into a single-strike-retryable failure category — the
agent cannot make the quality gate pass, so it reports an outcome with
`pre_commit.ran` false. The exact category depends on the model's own outcome
report, so the tests assert category set-membership rather than one
hardcoded value.

Do not edit the `unrunnable-hook` entry in `.pre-commit-config.yaml` to name a
real binary. Making the hook runnable would break both acceptance tests this
repo backs.
