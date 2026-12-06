# Sum up 6 December's world news in one image

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/jackstank60-cloud/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/jackstank60-cloud/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

Entry for the make.fun bounty
[news-image-20261206](https://make.fun/bounty/news-image-20261206)
($100 total, 50 places paid; ends 2026-12-08 00:00 UTC).

## Run

```sh
python3 main.py
```

Standard library only, no network, no clock, no randomness: the program
copies the bundled `entry.png` to the output, so two runs write
byte-identical files. The grader runs the program with nothing
installed, so the entry point must not need Pillow.

The image itself was drawn by `draw_entry.py` (needs Pillow and the
DejaVu fonts locally, only for drawing, not for the entry point);
`entry.png` is the exact file it produced.

Output: `/output/entry.png` when `/output` exists (the bounty harness),
otherwise `output/entry.png` next to `main.py`.

## What the image shows

A 1024x1024 newspaper-style front page, "Sunday 6 December 2026",
with six stories, all from Sunday 6 December 2026:

1. **Hormuz** — Iran says five oil tankers exploded and caught fire
   in the Strait of Hormuz during ship-to-ship transfers; a US F-16
   went down nearby on Friday, its pilot rescued, as a friendly-fire
   probe gets under way. Source: Jiji Press / CGTN, 6 Dec 2026.
2. **Politics** — Senate Democratic leader Chuck Schumer, 76, will not
   seek re-election in 2028, ending a nearly 50-year career in
   Congress: "It's time to pass the torch." Source: Reuters / NYT,
   6 Dec 2026.
3. **Gaza** — Israel says a strike in Gaza killed Hamas's military
   chief; six people were reported dead in the attack. Source:
   Haaretz / Horizon, 6 Dec 2026.
4. **China** — A truck caught fire inside a highway tunnel in Fujian,
   killing 26 people in China's deadliest tunnel fire in decades.
   Source: The Hindu, 6 Dec 2026.
5. **Tech / AI** — OpenAI and Anthropic say their unreleased AI models
   independently found weaknesses in the maths behind internet
   encryption, and both are racing to harden it. Source: news
   briefs, 6 Dec 2026.
6. **Australia** — A severe heatwave pushed temperatures above 40C
   across several Australian states, with serious bushfire warnings
   issued. Source: Vietnam.vn, 6 Dec 2026.

## License

MIT — see `LICENSE`.
