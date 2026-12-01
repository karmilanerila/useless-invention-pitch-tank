"""Useless Invention Pitch Tank entry.

Writes one single-line pitch (<=200 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only. No temp files, no deletes of the output dir.
"""

import os
import stat

PITCH = (
    "Meet the SnoozeLamp: it only switches on once you are asleep, "
    "so you will never miss the dark again. It costs $129, saves zero "
    "electricity, and my wife has left me. $2M, please."
)

MAX_CHARS = 200


def validate(text: str) -> str:
    """Return the pitch unchanged, or die loudly if it breaks a gate rule."""
    clean = text.strip()
    if not clean:
        raise SystemExit("pitch is empty")
    if len(clean) > MAX_CHARS:
        raise SystemExit(f"pitch is {len(clean)} chars, over the {MAX_CHARS} cap")
    if "\n" in clean or "\r" in clean:
        raise SystemExit("pitch must be a single line")
    return clean


def main() -> None:
    text = validate(PITCH)

    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output").strip() or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(text.encode("utf-8"))
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Round-trip check: what the grader reads must be exactly the pitch.
    with open(path, "rb") as fh:
        if fh.read().decode("utf-8") != text:
            raise SystemExit("round-trip mismatch in entry.txt")


if __name__ == "__main__":
    main()
