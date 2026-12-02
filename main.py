"""The Houseplant's Complaint, One Line (make.fun program/v1).

Writes one text message from a thirsty houseplant to /output/entry.txt.
Final line: the fake-plant accusation, winner of the candidate sparring
against the published judge criteria (scene, laugh, originality, plant
voice, tight line ending on its strongest word).
"""

import os
import pathlib

LINE = "You watered the fake plant again while I watched from my pot, dying."


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
