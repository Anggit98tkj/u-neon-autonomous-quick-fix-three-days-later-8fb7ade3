import os
from pathlib import Path

ENTRY = (
    "Quick fix shipped! Only three days and a full rewrite, and now the bug "
    "is gone, the app is unrecognizable, and everyone's muscle memory has "
    "been respectfully retired."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
