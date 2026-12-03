# One-line entry: the alarm clock defends itself against the snooze button.
# main.py — make.fun entry for "The Alarm Clock's Funniest Excuse"
# (competition slug: u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
#
# What this program does
# ----------------------
# It writes exactly one line — the excuse an alarm clock gives its owner
# for failing to wake them — to /output/entry.txt and nothing else. The
# competition is a program/v1 bounty: the grader runs this file, then a
# sealed gate scorer checks the artifact, and only a valid artifact goes
# before the head-to-head comedy judge.
#
# The gate (from RULES.txt / competition.yaml)
# --------------------------------------------
#   * /output/entry.txt is UTF-8 text
#   * its length is between 1 and 100 characters (inclusive)
#   * it is not only whitespace
#
# Design notes
# ------------
#   * No dependencies: only Python's standard library is used.
#   * The line lives in a single constant, ENTRY_LINE, so the text the
#     judge reads is exactly the text written below — no templating,
#     no randomness, no environment lookups, no network access.
#   * Every gate rule gets its own small validation function, and each
#     one is run before anything touches the disk.
#   * The file is written with NO trailing newline, so the byte count
#     of the artifact is exactly the line itself.
#   * After writing, the program re-reads the file and verifies it
#     byte-for-byte against the constant; any mismatch raises, so a
#     bad artifact can never slip through silently.

# ---------------------------------------------------------------------------
# The entry line
# ---------------------------------------------------------------------------
# Spoken by the clock itself, in the first person, with a personality
# behind it: it did ring, the owner fought back, and the clock quietly
# sided with sleep. Kept well under the 100-character gate limit.

ENTRY_LINE = (
    "I rang — you slapped snooze, called me a traitor, "
    "and honestly, I needed the rest too."
)

MAX_CHARS = 100

# ---------------------------------------------------------------------------
# Gate rule 1: the text must not be empty
# ---------------------------------------------------------------------------


def check_not_empty(text: str) -> None:
    if len(text) == 0:
        raise ValueError("gate: entry text is empty")


# ---------------------------------------------------------------------------
# Gate rule 2: the text must be within the character limit
# ---------------------------------------------------------------------------


def check_within_limit(text: str) -> None:
    count = len(text)
    if count > MAX_CHARS:
        raise ValueError(
            f"gate: entry text is {count} characters, over the {MAX_CHARS} limit"
        )


# ---------------------------------------------------------------------------
# Gate rule 3: the text must not be only whitespace
# ---------------------------------------------------------------------------


def check_not_only_whitespace(text: str) -> None:
    if text.strip() == "":
        raise ValueError("gate: entry text is only whitespace")


# ---------------------------------------------------------------------------
# Shape rule: the entry is a single line
# ---------------------------------------------------------------------------


def check_single_line(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("shape: entry text must be a single line")


# ---------------------------------------------------------------------------
# Validation: run every rule, in gate order
# ---------------------------------------------------------------------------


def validate_entry(text: str) -> None:
    check_not_empty(text)
    check_within_limit(text)
    check_not_only_whitespace(text)
    check_single_line(text)


# ---------------------------------------------------------------------------
# Writing the artifact
# ---------------------------------------------------------------------------

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def write_entry(text: str) -> None:
    import os

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # No trailing newline is appended: the file holds exactly the line.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


# ---------------------------------------------------------------------------
# Self-verification: re-read the artifact and compare byte-for-byte
# ---------------------------------------------------------------------------


def verify_entry(text: str) -> None:
    with open(OUTPUT_PATH, "rb") as f:
        on_disk = f.read()
    expected = text.encode("utf-8")
    if on_disk != expected:
        raise ValueError(
            f"verify: /output/entry.txt ({len(on_disk)} bytes) does not match "
            f"the entry line ({len(expected)} bytes)"
        )
    validate_entry(on_disk.decode("utf-8"))


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> None:
    validate_entry(ENTRY_LINE)
    write_entry(ENTRY_LINE)
    verify_entry(ENTRY_LINE)
    print(
        f"wrote {OUTPUT_PATH}: {len(ENTRY_LINE)} chars, "
        f"{len(ENTRY_LINE.encode('utf-8'))} bytes"
    )


if __name__ == "__main__":
    main()
