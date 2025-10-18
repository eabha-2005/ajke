# Temporary exercise test policy

To keep CI green while exercises are still being implemented, we temporarily neutralize exercise tests.

How it works:
- Any test that targets an incomplete exercise should be marked with `@pytest.mark.exercise`.
- `conftest.py` automatically marks those tests as `xfail(strict=False)`, so they do not fail CI if they are failing or still unimplemented.
- This behavior can be disabled locally by either:
  - Running `pytest --run-exercise-tests`, or
  - Setting the environment variable `RUN_EXERCISE_TESTS=1`.

Re-enabling exercise tests (once exercises are implemented):
1) Remove the temporary xfail behavior:
   - Option A (preferred): Delete or update the logic in `conftest.py` that automatically xfails `@pytest.mark.exercise` tests.
   - Option B: Update your CI to run with `RUN_EXERCISE_TESTS=1` or pass `--run-exercise-tests` in your test command.
2) Keep or remove the `exercise` marker:
   - You may keep the marker for organization, or remove it from tests once they're implemented.
3) Optional cleanup:
   - Update `pytest.ini` to remove the explanatory comments and the temporary note once no longer needed.

Notes:
- `pytest.ini` registers the `exercise` marker and sets `xfail_strict = false` to avoid XPASS causing CI failures while tests are in this temporary state.
- This is a temporary arrangement. Remove it as soon as the exercises are implemented and passing.

TODO:
- Remove the automatic xfail for `@pytest.mark.exercise` tests in `conftest.py` once the exercises are fully implemented and passing.
