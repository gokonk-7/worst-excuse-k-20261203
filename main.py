"""Worst excuse for replying "k" to a three-paragraph message.

Writes one funny one-line excuse to /output/entry.txt
(or $OUTPUT_DIR/entry.txt when OUTPUT_DIR is set, for local runs).

make.fun competition:
  u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707
"""

import os
import sys

ENTRY = (
    "I read your three paragraphs twice, wrote a four-paragraph reply, "
    "deleted the whole thing, and sent k \u2014 it\u2019s the only sentence "
    "that can\u2019t be screenshotted and used against me in a fight."
)


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    line = ENTRY.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 280, f"entry must be 1-280 chars, got {len(line)}"

    # The entry file must end without a trailing newline: the kit expects
    # exactly the 186-character line, nothing after it.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)

    print(f"Wrote {len(line)} characters to {path}")
    print(line)

    # Verify what was actually written: no trailing newline, same length.
    with open(path, "rb") as f:
        raw = f.read()
    assert not raw.endswith(b"\n"), "entry.txt must not end with a newline"
    assert len(raw.decode("utf-8")) == len(line), "entry.txt length mismatch"
    return 0


if __name__ == "__main__":
    sys.exit(main())
