"""One line, one year out: AI stocks or Bitcoin.

The call: Bitcoin. AI stocks have priced in a decade of genius and must
re-prove it every earnings season; one soft quarter of guidance and the
multiple compresses. Bitcoin's supply schedule never guides down, and
that asymmetry is the whole trade for the next twelve months.
"""

import os

LINE = (
    "Bitcoin takes the year. AI stocks priced in a decade of genius, "
    "and one soft quarter reprices genius. Scarcity doesn't do guidance."
)

HEDGES = ("maybe", "might", "could go either", "on the other hand", "perhaps")


def check(line: str) -> None:
    """Hold the line to the brief: one line, <=180 chars, commits to a side."""
    assert 1 <= len(line) <= 180, f"{len(line)} characters, cap is 180"
    assert "\n" not in line, "must be a single line"
    assert line.isascii(), "must be plain English text"
    lowered = line.lower()
    assert "bitcoin" in lowered, "must name the side it picks"
    assert "ai stocks" in lowered, "must name what it beats"
    for hedge in HEDGES:
        assert hedge not in lowered, f"hedging word found: {hedge}"


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)
    print(f"{len(LINE)} characters, cap 180")


if __name__ == "__main__":
    main()
