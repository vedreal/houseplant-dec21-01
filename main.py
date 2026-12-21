"""One Line From a Houseplant That Has Given Up.

Writes the single-line entry to /output/entry.txt. Standard library
only, no network, no input.
"""

import os

LINE = (
    "I've stopped reaching for the window; the cat visits weekly, "
    "you water monthly, and I've accepted the cat as my caregiver."
)


def check(line: str) -> None:
    # Gate: one line, 1 to 160 characters, UTF-8, no explanation. The
    # line carries no links, account names or personal details.
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line and line.strip() == line
    assert "http" not in line and "@" not in line


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
