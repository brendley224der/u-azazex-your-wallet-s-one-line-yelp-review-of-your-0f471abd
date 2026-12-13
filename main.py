"""Your Wallet's One-Line Yelp Review of Your Spending — make.fun entry.

Pure Python standard library. Writes one Yelp-style review, spoken by a
tired wallet about its owner, to /output/entry.txt. Deterministic: the
same line on every run, no randomness, no network, no input files.

The line (188 characters, gate is 1-199) was picked from the candidates
in DRAFTS.md: a visual two-star rating, Yelp's own Ambience/Service
framing, two wallet-only specifics (sat on in a back pocket since 2019;
a $47 LED toilet light bought at 2:14 a.m. plus a Headspace subscription
unopened since March), and a fond sting to close — the wallet still
shows up on payday.
"""

import os

LINE = (
    "★★☆☆☆ Ambience: sat on in his back pocket since 2019. "
    "Service: raided at 2:14 a.m. for a $47 LED toilet light, "
    "billed monthly for Headspace unopened since March. "
    "I still show up on payday."
)


def check_line(line: str) -> None:
    """Guard the brief's hard limits before anything is written.

    One line of 1-199 characters of UTF-8 text, not only whitespace —
    if a future edit breaks the gate, fail loudly instead of silently
    entering an ineligible line.
    """
    assert line == line.strip() and "\n" not in line, "must be one line"
    assert 1 <= len(line) <= 199, "must fit the 1-199 character gate"
    assert line.strip(), "must not be only whitespace"
    # Yelp voice: the review must open with its star rating and keep the
    # Ambience/Service framing that makes it read as a review, not a quip.
    assert line.startswith("★★☆☆☆ "), "must open with the two-star rating"
    assert "Ambience:" in line and "Service:" in line, "keep Yelp framing"


def main() -> None:
    check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
