"""conftest.py — add src/ to sys.path so tests resolve the package."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))
