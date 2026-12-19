import os

# The advice sounded harmless in a motivational poster.
# Fake confidence, nod at the spreadsheet, survive the meeting.
# But the performance was a little too convincing,
# and management mistook bluffing for genuine expertise.
# Now every broken formula in the building routes here,
# every pivot table arrives with a hopeful message,
# and the faker has become the unofficial help desk
# for a program they still quietly search tutorials for.

ENTRY = "'Fake it till you make it' — I faked knowing Excel so well they promoted me to the person everyone asks about Excel."
MAX_CHARS = 140  # the gate accepts 1..140 characters


def entry_text():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the gate"
    return text


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
