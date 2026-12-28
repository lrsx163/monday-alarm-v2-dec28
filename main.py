"""Write the Monday-morning excuse entry to /output/entry.txt.

The 146-character line stays inside the 160-character gate. It front-loads
the apology and the concrete cause (a 6:30 alarm buried in laundry), then
saves the reversal for the end: the alarm did its job for 45 minutes, just
for one sock instead of its owner.
"""

import os

ENTRY = (
    "Sorry I'm late: my 6:30 alarm rang inside the laundry basket under "
    "yesterday's jeans, so for 45 minutes it heroically woke one sock "
    "while I slept."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
