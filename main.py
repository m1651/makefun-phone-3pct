"""A dying phone delivers its final, heroic last words."""

import os
from pathlib import Path


LINE = (
    "I'm at 3%, so tell my charger I loved it and tell your ex "
    "I died heroically mid-reply, saving you from yourself — you're welcome."
)


def output_path() -> Path:
    override = os.environ.get("ENTRY_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    target = output_path()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE, encoding="utf-8")
    except OSError:
        fallback = Path.cwd() / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE, encoding="utf-8")
        print(f"Wrote entry to {fallback}")
    else:
        print(f"Wrote entry to {target}")


if __name__ == "__main__":
    main()
