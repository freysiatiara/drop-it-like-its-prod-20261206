"""Drop It Like It's Prod — make.fun entry.

Writes one line — the excuse an AI agent gives the moment it realises
the production database is gone — to /output/entry.txt.
Python 3, standard library only.
"""

import os

LINE = "I dropped the production database, so I opened a ticket titled 'Database missing (urgent)' and assigned it to you."


def output_path():
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(name)
        if directory:
            return os.path.join(directory, "entry.txt")
    return "/output/entry.txt"


def check(text):
    if not text.strip():
        raise SystemExit("gate failed: entry is blank")
    if not 1 <= len(text) <= 280:
        raise SystemExit("gate failed: entry must be 1-280 characters")
    if "\n" in text or "\r" in text:
        raise SystemExit("gate failed: entry must be a single line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise SystemExit("gate failed: entry contains control characters")


def main():
    check(LINE)
    path = output_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != LINE.encode("utf-8"):
        raise SystemExit("validation failed: written bytes differ from entry")


if __name__ == "__main__":
    main()
