"""Write the one-line excuse for the missed 9 AM call to /output/entry.txt.

The line dodges the worn alarm-clock / traffic / oversleeping excuses: a
plumber arriving at 8:58, shutting off the water, and needing a flashlight
held in the sender's teeth until 9:20 is specific, believable, explains why
the sender could not talk, and lands its image without explanation.
"""

import os

ENTRY = (
    "Sorry — at 8:58 the plumber shut off our water, "
    "then had me hold a flashlight in my teeth until 9:20."
)


def main() -> None:
    # Gate check: the contest takes a single line of 1-120 characters.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 120, len(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
