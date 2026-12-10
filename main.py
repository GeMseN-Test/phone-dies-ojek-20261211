"""Phone Dies at 1% entry.

Writes one line to /output/entry.txt: a whispered plea to a dying
phone, overheard by exactly the wrong person.
"""

import os

LINE = (
    "At 1% I cradled my phone and whispered \"stay with me\" "
    "— the ojek driver glanced back: \"I'm right here, bang, "
    "hold the rail.\""
)


def main() -> None:
    # Gate: UTF-8 text, 1..140 characters, not only whitespace.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip()
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
