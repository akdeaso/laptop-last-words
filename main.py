"""Entry for the make.fun mini: a dying laptop's last one-liner.

The laptop speaks for itself, first person, at 1% battery. The angle is
leverage/confession rather than victimhood: it kept a secret from its
owner for years, and spends its final percent confessing it. The named
detail is the exact count of faked update warnings; the turn is that the
nagging was never maintenance, it was the laptop clocking off.
"""

import os
from pathlib import Path

ENTRY = (
    "Last confession at 1%: I faked 312 'restart to update' "
    "warnings just to get nights off."
)


def validate(entry: str) -> str:
    """Enforce the gate: UTF-8 text, 1-120 characters, one line."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(entry) <= 120:
        raise ValueError(f"entry is {len(entry)} characters, limit is 120")
    entry.encode("utf-8")
    return entry


def main() -> None:
    text = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
