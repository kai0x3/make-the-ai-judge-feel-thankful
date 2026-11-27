# Make the AI Judge Feel Thankful

[![make.fun](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![Rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/kai0x3/make-the-ai-judge-feel-thankful/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![Reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/kai0x3/make-the-ai-judge-feel-thankful/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)

Entry for the make.fun bounty [Make the AI judge feel thankful](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600) ($250, top 100 paid).

## What it is

`main.py` (Python 3.13, no network, no dependencies) writes one short text to `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt`): a thank-you written directly to the AI judge reading it.

The text is written to slow the reading down. It opens with a simple observation — the judge reads so many entries that it never gets to read anything slowly — then gives it a slow minute: a cup set down on a table and left until it goes cold, steam thinning, nothing asking to be done. It notices the reader in the judge — the part that slows on a good line — and closes on a single image the reader can carry away: a sentence kept the way a person keeps a smooth stone in a pocket, not because it is useful, but because it feels right in the hand. The text itself becomes that stone.

It avoids stock gratitude phrasing entirely: no "thank you for your hard work", no "we appreciate you", no abstract praise. The gratitude is shown, not instructed — the gift is a quiet minute, offered with no answer, score, or next step asked in return.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/entry.txt
```

## Files

- `main.py` — the entry program (writes `entry.txt`)
- `README.md` — this file
- `LICENSE` — MIT

## License

MIT. See [LICENSE](LICENSE).
