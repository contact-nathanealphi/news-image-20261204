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

- 40 stories: 3 leads, 12 supporting cards, 25 one-line briefs, each labelled
  CONFIRMED / REPORTED / SCHEDULED / FORECAST, with sources printed in the image.
- Every story happened or was first reported on 4 December 2026 in some time
  zone, or is scheduled for that day; a DATE CHECK panel lists what was left
  out for belonging to another day.
- Region chips, field counts and the banner totals are computed from the data
  in code and asserted; map pins 1–12 match the card numbers.
- Scenes are drawings, not photos. All times UTC.

Run it:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Two runs produce byte-identical output. Fonts (DejaVu, bundled in `fonts/`)
are loaded relative to the script.

## License

MIT — see [LICENSE](LICENSE).
