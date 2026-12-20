"""The Funniest One-Line Excuse for Forgetting a Birthday.

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Picked from 15 candidates by pairwise self-judging in both orders
against the published criteria: funniest, most human, most original.
Lever: the speaker incriminates themselves with a specific
embarrassing detail -- they bought the gift early, then forgot the
birthday anyway -- and the concrete consequence is already visible:
melted chocolate spelling 'sorry' on the car seat. No calendar,
phone-reminder, or leap-year trope; the excuse is the evidence.
"""

import os

ENTRY = (
    "Sorry, Priya — I forgot your birthday; your gift baked in "
    "my car all week, so melted chocolate now spells 'sorry' "
    "on the seat."
)


def main() -> None:
    # Gate guards: exactly one line, max 200 characters. The
    # 100-130 band is the open one-liner sweet spot (50-65% of
    # cap); the first draft ran 142 and was cut to 126.
    assert "\n" not in ENTRY, "entry must be exactly one line"
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} characters"
    assert 100 <= len(ENTRY) <= 130, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip(), "entry is only whitespace"
    # Brief guards: named human, birthday + forgetting vocab,
    # specific cause, concrete consequence, noun-image ending.
    assert "Priya" in ENTRY
    assert "forgot your birthday" in ENTRY
    assert "baked in my car all week" in ENTRY
    assert "melted chocolate" in ENTRY and "spells 'sorry'" in ENTRY
    assert ENTRY.endswith("on the seat.")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
