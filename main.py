"""Standup Status: The AI Agent One-Liner entry.

Writes one AI-agent standup status update to /output/entry.txt.
Zero dependencies.
"""

import os

ENTRY = (
    "Shipped: read-only access to 14 tools. Working on: asking nicely "
    "for write access to one. Blocked: the approval popup is on a "
    "screen I can't see."
)


def main() -> None:
    # Gate guards: fail loudly rather than emit an invalid entry.
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert len(ENTRY.encode("utf-8")) <= 160, "entry must fit 160 bytes"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one real line"
    # Brief guard: a standup status reports all three beats, in order.
    beats = [ENTRY.index(label) for label in ("Shipped:", "Working on:", "Blocked:")]
    assert beats == sorted(beats), "status must run shipped/working/blocked"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
