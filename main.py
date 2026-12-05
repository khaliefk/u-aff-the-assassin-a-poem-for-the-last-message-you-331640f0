"""Writes one poem about the last message never sent to /output/entry.txt."""

import os

POEM = """Draft

I fixed the tap in the kitchen.
Ten minutes. One washer, the small black ring
you kept in the tobacco tin with the screws.

I typed it standing at the sink,
thumbs wet, your number still first in my phone,
under Dad, above the dentist.

The pipes knocked once, then settled.
The water ran clear and I wanted you to know
the house was holding. I wanted to hear you say
ten minutes, eh, took you long enough.

I did not send it. The draft sits there still,
under the messages from the funeral home,
above the one about your coat.

The phone keeps asking to update.
I press later, later, later,
saving the tap, the ten minutes, the clear water
for the day I can stand to hear back
from nobody at all.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(POEM)


if __name__ == "__main__":
    main()
