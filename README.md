# The Worst Excuse for Replying "k" to a Three-Paragraph Message

Entry for the make.fun bounty: https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707

## The entry

> I read your three paragraphs twice, wrote a four-paragraph reply, deleted the whole thing, and sent k — it’s the only sentence that can’t be screenshotted and used against me in a fight.

Character count: 186 (one line, within the 1–280 limit).

## How to run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`. For a local run, override the
output directory:

```sh
OUTPUT_DIR=/tmp/worst-excuse-out python3 main.py
```

The program asserts the entry is non-empty, a single line, and 1–280
characters before writing it.

## License

MIT — see [LICENSE](LICENSE).
