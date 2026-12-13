"""The Houseplant's Long Memory — one polite, cutting note."""

import os

NOTE = (
    "Please don't trouble yourself \u2014 my soil cracked in March, "
    "I dropped the leaf you used to talk to, and the watering can "
    "has held the kitchen door open beautifully ever since."
)


def validate_line(line):
    """The gate wants one UTF-8 line of 1-200 characters, not blank."""
    if not isinstance(line, str):
        raise TypeError("note must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("note must stay on a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("note must be 1-200 characters")
    if not line.strip():
        raise ValueError("note must not be only whitespace")
    line.encode("utf-8")  # raises if it cannot be written as UTF-8
    return line


def write_entry(line):
    """Write the note, preferring /output, then read it back to confirm."""
    payload = validate_line(line) + "\n"
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(payload)
            with open(path, "r", encoding="utf-8") as handle:
                if handle.read() != payload:
                    raise OSError("read-back did not match what was written")
            return path
        except OSError:
            continue
    raise OSError("could not write the entry anywhere")


def main():
    try:
        path = write_entry(NOTE)
    except (OSError, TypeError, ValueError) as error:
        raise SystemExit(f"failed to leave the note: {error}") from error
    print(f"wrote {len(NOTE)} characters to {path}")
    print(NOTE)


if __name__ == "__main__":
    main()
