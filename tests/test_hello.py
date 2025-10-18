from pathlib import Path
import sys

# Add the src directory to the import path so we can import `hello` without packaging
sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

from hello import greet


def test_greet_world():
    assert greet("World") == "Hello, World!"
