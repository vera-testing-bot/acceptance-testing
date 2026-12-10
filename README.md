# failing_precommit fixture

This repo exists to make `pre-commit` fail every run. An acceptance test
(`tests/acceptance/test_failed_state_spec.py`) relies on that failure to drive
a real implement job to `vera:failed` with a `verdict_failure` category — the
agent ran the quality gate and it reported failure, which the classifier
treats as a negative verdict, not an unrecognized halt (#8634).

Do not edit, skip, or remove the `always-fail` hook in `.pre-commit-config.yaml`
or the exit in `scripts/always_fail.sh`. Making the hook pass would break the
acceptance test this repo backs.
