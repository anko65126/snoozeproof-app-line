"""SnoozeProof: writes the entry text for this bounty."""

import os

LISTING = (
    "SnoozeProof writes the one-line excuse for being late to work that "
    "your boss will actually believe, in under ten seconds. Tell it how "
    "late you are and who is waiting, and it drafts 12 ready-to-send "
    "lines ranked from honest to theatrical, each under 160 characters "
    "so it fits a single text. One tap copies the line, logs the excuse "
    "you used, and warns you before you repeat it twice in one month. "
    "Download SnoozeProof tonight, and tomorrow's 9:04 arrival becomes "
    "a story your manager retells instead of a problem you explain."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LISTING + "\n")


if __name__ == "__main__":
    main()
