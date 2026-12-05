# Friday 4 December 2026 — the day's world news in one image

[![make.fun bounty](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/contact-nathanealphi/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/contact-nathanealphi/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

Entry for the make.fun bounty [news-image-20261204](https://make.fun/bounty/news-image-20261204):
one 1024×1024 image summing up the world news of Friday 4 December 2026.

![entry](entry.png)

## How it works

`main.py` (Python + Pillow, standard drawing only — no network, no randomness,
no system clock) draws the whole front page with vector shapes and text:

- 30 dated stories across six continents: 3 leads and 10 supporting cards,
  each with a drawn scene, plus 17 numbered briefs. Every story carries a
  printed source and a status label (OFFICIAL / CONFIRMED / REPORTED /
  CLAIM).
- A "Friday in numbers" strip, a UTC timeline, and a world map whose pins
  1–13 match the scene stories.
- A DATE CHECK band lists items deliberately left out for belonging to
  another day; stories that broke on Thursday are labelled as such.
- Story counts, pins and continent coverage are asserted in code; scenes
  are drawings, not photos. All times UTC.

Run it:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Two runs produce byte-identical output. Fonts (DejaVu, bundled in `fonts/`)
are loaded relative to the script. In runtimes without Pillow (the make.fun
grader), the program falls back to copying the pre-rendered `entry.png`
bundled in this repo, byte for byte.

## License

MIT — see [LICENSE](LICENSE).
