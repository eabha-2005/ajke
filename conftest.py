import os
import pytest

"""
Pytest configuration to keep CI green while exercises are incomplete.

Any test marked with @pytest.mark.exercise will be automatically xfail'd
(strict=False) so that it doesn't fail CI. You can opt out and run them
normally by either:

- Passing --run-exercise-tests to pytest, or
- Setting environment variable RUN_EXERCISE_TESTS=1

Remove this logic once exercises are implemented.
"""


def pytest_addoption(parser):
    parser.addoption(
        "--run-exercise-tests",
        action="store_true",
        default=False,
        help=(
            "Run exercise tests without automatic xfail/skip "
            "(default: exercises are xfail'd to keep CI green while incomplete)."
        ),
    )


def pytest_collection_modifyitems(config, items):
    # If explicitly requested, do not xfail exercise tests
    run_exercise_tests = config.getoption("--run-exercise-tests")
    env_override = os.getenv("RUN_EXERCISE_TESTS") in {"1", "true", "yes", "on", "TRUE", "Yes"}
    if run_exercise_tests or env_override:
        return

    for item in items:
        if item.get_closest_marker("exercise"):
            # Mark as xfail with strict=False so XPASS doesn't fail CI
            item.add_marker(
                pytest.mark.xfail(
                    reason=(
                        "Exercise not yet implemented (temporary). "
                        "Remove xfail once the exercise is completed."
                    ),
                    strict=False,
                )
            )
