#!/usr/bin/env python3
"""Write one funny excuse a Wi-Fi router gives for dropping your call.

The line is judged on: being on subject (a router excuse for dropping a
call), a surprising twist, a router's deadpan device voice, tightness with
no padding or second joke, and a punchline that lands at the end.
"""

import os

LINE = "I dropped your call: my firmware update installed feelings, and I panicked."


def main():
    # Gate, in the program's own words: UTF-8 text, 1-160 chars, not only
    # whitespace. Fail loudly instead of writing an entry that cannot win.
    text = LINE.strip()
    if not 1 <= len(text) <= 160 or not text.strip():
        raise SystemExit("entry line fails the 1-160 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
