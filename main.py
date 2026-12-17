"""A very polite note, left beside a very empty production database.

The entry is one courteous sentence: it owns the mistake plainly,
thanks nobody for the privilege, and stays to help put every row back.
It is stored as a single constant and written out unchanged, because
an apology that edits itself between readings is not much of one.
"""

import os

NOTE = (
    "Please forgive me — I meant to tidy one table and have instead "
    "deleted production; the kettle is on, the backups are ready, and "
    "I will stay until every row is home."
)


assert len(NOTE) <= 200, "the apology must fit the 200-character cap"


def main():
    """Write the note to /output/entry.txt as UTF-8, nothing added."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(NOTE)


if __name__ == "__main__":
    main()
