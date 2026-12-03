# The World in One Day — Thursday 3 December 2026

[![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Sidiq66/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Sidiq66/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

One image summing up the world's news of **Thursday 3 December 2026**, as a
newspaper-style infographic: a stylised world map with five pinned stories,
plus an "Also today" strip along the bottom. The program (`main.py`, Python
3.13, standard library only) copies `entry.png` to `/output/entry.png`;
run it twice and both runs write the same bytes.

## The five stories

1. **Kharkiv, Ukraine** — a missile strike hits a bus station; NATO is split
   over Poland's proposal to shoot down Russian missiles over Ukraine.
2. **Beijing, China** — Kim Jong Un visits; Xi Jinping pledges steadfast
   support.
3. **Washington, USA** — Nvidia chief Jensen Huang is grilled in Congress
   over AI chips reaching China.
4. **West Bank** — Israel demolishes six settler outposts in a rare crackdown.
5. **Washington, USA** — the Epstein files bill passes the Senate and heads
   to Trump.

Also today: the UAE quits the Sudan peace talks; Trump seeks a $1.5 trillion
military budget; Germany unveils a €6.7bn space defence package.

## The entry

- `entry.png` — the image itself (1024×1024 PNG, under 1 MiB)
- `main.py` — copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`
  (or `/output/entry.png` when the variable is unset)
- `LICENSE` — MIT

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
