"""Write one concrete Friday production hotfix subject to entry.txt."""

import os
from pathlib import Path


SUBJECT = "fix(prod): restore \"unused\" db password removed in Friday's 5pm cleanup"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    (Path(output_dir) / "entry.txt").write_text(SUBJECT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
