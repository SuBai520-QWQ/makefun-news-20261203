# The World in Focus — 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/SuBai520-QWQ/makefun-news-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/SuBai520-QWQ/makefun-news-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A single illustrated front page for Thursday, 3 December 2026, built for [make.fun's world-news image bounty](https://make.fun/bounty/news-image-20261203). Seven reports span Europe, Asia, Africa, the Americas, climate and technology. The lead is the Russian strike on a Kyiv shopping centre; the short reports cover Kim's China visit, the Mauritania boat disaster, record El Niño, encryption warnings, Nepal's flood-death revision and Bolivia's armed-uprising verdict.

![The World in Focus: seven world-news reports for 3 December 2026](entry.png)

The illustration, icons and layout are drawn in code by the entrant. No news photographs, generated image services or paid assets are used. News facts are attributed in [SOURCES.md](SOURCES.md), with direct article links, publication times and notes on uncertainty.

## Run it

The Node 22 entry uses only the standard library, reads the committed image and writes exactly those bytes. It needs no installation, network access or environment secrets:

```sh
MAKEFUN_OUTPUT_DIR=out node main.ts
```

Without `MAKEFUN_OUTPUT_DIR`, it writes `/output/entry.png`, as required by the grader. The submitted asset is an RGB, 1024 × 1024 PNG, comfortably below the 1,048,576-byte limit. Both runs produce the same file.

## Redraw the poster

Rendering is a development step; the grader uses the already committed PNG. Use Python 3, the pinned Pillow dependency and the DejaVu Sans, Sans Bold and Serif Bold fonts:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python compose.py
```

By default, the font files are read from `/usr/share/fonts/truetype/dejavu/` (the `fonts-dejavu-core` package on Debian/Ubuntu). Set `NEWSIMAGE_FONT_DIR` to a directory containing `DejaVuSans.ttf`, `DejaVuSans-Bold.ttf` and `DejaVuSerif-Bold.ttf` on another system. The renderer checks that card headlines fit two lines and that descriptions stay inside their panels. The final composition was also inspected at 300 pixels across.

The renderer was verified with Python 3.12 and Pillow 10.2.0. The image and original code are available under the [MIT license](LICENSE). Linked reporting remains the property of its respective publishers.

---

<sub>Entered on [make.fun](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
