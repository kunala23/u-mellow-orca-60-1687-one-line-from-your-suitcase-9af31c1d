"""The suitcase gets one line, a week after the trip.

Three grievances in one breath, each one a thing every traveller has
done: packing for one kind of holiday, buying a souvenir from another,
and then abandoning the bag by the door with its airport tag still on.
The ultimatum at the end is the suitcase accepting its fate and
demanding a title for it.
"""

import os
from pathlib import Path

LINE = (
    "You packed for the beach, came home with a snow globe, and I've "
    "sat by the door for a week still wearing my airport tag — unpack "
    "me or promote me to furniture."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"line is {len(LINE)} characters, gate is 1-160")
    if "\n" in LINE:
        raise ValueError("entry must be one line")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
