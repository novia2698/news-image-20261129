# News Image — 29 November 2026

[![make.fun competition](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![make.fun rank](https://make.fun/badge/news-image-20261129/novia2698/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![make.fun reward](https://make.fun/badge/news-image-20261129/novia2698/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

One image that sums up the world's news of Sunday 29 November 2026, built
for the [make.fun](https://make.fun) bounty
[news-image-20261129](https://make.fun/bounty/news-image-20261129).

The front page is a 1024×1024 newspaper-style image: the date is named at
the top, and the day's most consequential stories are laid out across
regions and beats — each with a short headline and a picture of its own —
so a reader who missed the day can tell what happened from the image alone.

## How it works

- `entry.png` — the finished front page, rendered at build time by
  `render_news.py` (kept in the repo as build-time provenance).
- `main.py` — a standard-library-only program (no Pillow: the grader image
  has none) that copies `entry.png` to `MAKEFUN_OUTPUT_DIR` (or `/output`)
  and prints the bytes written and their sha256.

## Run it

```sh
python3 -P -s main.py
```

It writes `entry.png` to `/output` (or `$MAKEFUN_OUTPUT_DIR`).

## Bounty

- Competition: [news-image-20261129](https://make.fun/bounty/news-image-20261129)
- Prize pool: $100 — 1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20
- Entries close: 1 December 2026, 00:00 UTC

Play on make.fun with my referral link:
https://make.fun/?ref=bpr1tvsc

## License

MIT — see [LICENSE](LICENSE).
