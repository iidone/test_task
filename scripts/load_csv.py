from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1] / "app"))

from src.scripts.load_csv import main


if __name__ == "__main__":
    main()
