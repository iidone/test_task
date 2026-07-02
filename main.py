from pathlib import Path
import sys

sys.path.append(str(Path(__file__).parent / "app"))

from src.main import app

__all__ = ["app"]
