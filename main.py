"""One egg, one seriously upgraded breakfast.

Writes a single plain-text line (under 180 characters) to
``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (default ``/output``),
as UTF-8, using only the Python standard library.
"""

import os

ENTRY = (
    "Fry the egg in chilli crisp, spoon the hot oil over the yolk "
    "until it just sets, then slide it onto rice with a squeeze of lime."
)


def validate(text: str) -> str:
    """Ensure the entry satisfies the kit rules before writing."""
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(text)}")
    if len(text) >= 180:
        raise ValueError(f"entry must be under 180 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single plain-text line")
    text.encode("utf-8")  # must be UTF-8 encodable
    return text


def main() -> None:
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
