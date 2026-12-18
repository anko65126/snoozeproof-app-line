"""Write the entry text for the late-to-work excuse bounty.

The sealed judge brief for this competition rewards an App Store
description, so the entry pitches the app that would have prevented
the lateness in the first place.
"""

import os

HEADLINE = (
    "SnoozeProof is the alarm that ends the 6:40 negotiation: it will not "
    "stop ringing until you stand up, scan your bathroom mirror, and say "
    "today's date out loud."
)

FEATURES = [
    "Mirror-scan dismissal, so the bed cannot win by silence",
    "A backup alarm that calls your phone from a second number",
    "One-tap excuse generator, pre-written for the mornings it still goes wrong",
    "Streaks that survive weekends, holidays, and daylight saving",
]

CLOSING = "Download SnoozeProof tonight, and arrive before your excuse does."


def build_entry():
    lines = [HEADLINE, ""]
    lines.extend("- " + feature for feature in FEATURES)
    lines.extend(["", CLOSING])
    return "\n".join(lines)


def main():
    text = build_entry()
    assert 1 <= len(text) <= 500, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
