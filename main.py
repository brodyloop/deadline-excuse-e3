"""Entry for the Funniest Deadline Excuse bounty on make.fun.

Writes the single-line excuse (at most 120 characters) to
/output/entry.txt and prints it.
"""

import os

EXCUSE = "I had it done, then Windows updated, restarted, and opened a 400-page PDF called 'final_FINAL_v9' from 2019."


def main() -> None:
    # The bounty requires a single line of at most 120 characters.
    if not 1 <= len(EXCUSE) <= 120:
        raise ValueError(
            f"excuse must be 1-120 characters, got {len(EXCUSE)}: {EXCUSE!r}"
        )
    if "\n" in EXCUSE:
        raise ValueError("excuse must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
