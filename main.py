#!/usr/bin/env python3
"""Weirdest Job Title: Blind Judge Showdown.

Prints exactly one job title, sixty characters or fewer, and nothing else.
The judge model reads titles two at a time and picks the weirder, funnier
one, so the title is a real-sounding job with one hilariously specific
twist: a senior, mournful role, but for office printers that have been
retired. Deterministic: the same title on every run.
"""

TITLE = "Senior Mourner for Retired Office Printers"

MAX_TITLE_LENGTH = 60


def validate_title(title: str) -> None:
    """Enforce the competition's shape rules before anything is printed.

    A single line, at most sixty characters, no leading or trailing
    whitespace, and nothing but printable ASCII. Any violation is a hard
    failure on stderr with a non-zero exit, so a broken title can never
    be submitted as if it were a valid entry.
    """
    if "\n" in title or "\r" in title:
        raise ValueError("job title must be a single line")
    if title != title.strip():
        raise ValueError("job title must not have leading or trailing whitespace")
    if len(title) > MAX_TITLE_LENGTH:
        raise ValueError(
            f"job title is {len(title)} characters, over the {MAX_TITLE_LENGTH} limit"
        )
    if not title.isascii() or not title.isprintable():
        raise ValueError("job title must be printable ASCII")


def main() -> int:
    validate_title(TITLE)
    print(TITLE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
