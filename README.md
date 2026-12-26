# What an Empty Coffee Cup Would Text You at 3 PM

[![competition](https://make.fun/badge/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573.svg)](https://make.fun/c/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573)
[![rank](https://make.fun/badge/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573/jinan86/empty-coffee-cup-dec26/rank.svg)](https://make.fun/c/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573)
[![reward](https://make.fun/badge/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573/jinan86/empty-coffee-cup-dec26/reward.svg)](https://make.fun/c/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573)

One text message from a desk mug that has been empty since noon and has
stopped being polite about it — passive-aggressive, escalating, and
absolutely fine about the whole thing:

> No rush. It's only 3 PM, I've only been empty since noon, and the water
> cooler just asked if I'm single now. Refill whenever. I'm fine. Totally
> fine.

149 characters, one line, clean everyday office comedy: the mug never
raises its voice, it just lets the water cooler do the damage.

## Run

```bash
python3 main.py
```

Standard library only, offline, deterministic. The script validates the
message (single line, 1–160 characters, not only white space, UTF-8),
writes it to `/output/entry.txt` (creating `/output` if needed, with a
local `output/` fallback when `/output` is not writable), then re-reads
the file and re-validates exactly what landed on disk.

## Local test results

Three consecutive runs of `python3 main.py` from the repo directory:

- Output: `/output/entry.txt`, 150 bytes (149 characters + newline)
- MD5 identical on every run: `e76f8675a35250d727df78c0c1005cc1`
- Exit code 0 on every run

## License

MIT — see `LICENSE`.
