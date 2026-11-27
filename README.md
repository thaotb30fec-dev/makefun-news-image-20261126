# The World Today — Thursday 26 November 2026

[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/thaotb30fec-dev/makefun-news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/thaotb30fec-dev/makefun-news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126)

A make.fun `news-image-20261126` entry: one image that sums up the world's
news of Thursday 26 November 2026, laid out as a newspaper front page.

## The image

`image.png` (1024×1024, under 1 MiB) is a front page of **THE WORLD TODAY**
for Thursday 26 November 2026. The hero is the Thanksgiving nor'easter that
battered the US East Coast: floods, power out to 900,000 homes, and New
York's Macy's parade postponed for the first time in its 100-year history.
Around it, the day's other consequential stories, across regions and fields:

- **Ukraine** — the US approves a $622m F-16 maintenance package for Kyiv,
  paid for by Belgium, Denmark, the Netherlands and Norway.
- **Washington** — Trump presses Putin to pull back, calling the Ukraine war
  a "bloodbath".
- **India** — a Chennai couple donate 121 kg of gold ornaments to the
  Tirupati temple.
- **Egypt** — the Cairo fuel-tanker fire toll rises to 31; the driver is held.
- **Also today** — Trump defends Nvidia chief Huang; Gukesh draws Game 3 and
  the world chess match stands level; India marks Constitution Day; SpaceX
  wins US approval for a million-satellite plan; Tamil Nadu gives state staff
  15-day paternity leave; India's cheetah count rises to 62.

All stories are real and were reported on 26 November 2026 (sources: AFP,
Reuters, BBC, Al Jazeera, Economic Times). The hero is a generated
photographic image of the storm over Manhattan, composited into the front
page; masthead, headlines and decks are real text rendered crisply in code.

## The program

`main.py` (Python 3.13, standard library only) copies the bundled `image.png`
to `$MAKEFUN_OUTPUT_DIR/entry.png`. It first validates the bundle — the file
exists, fits the 1 MiB limit, starts with the PNG signature, declares
1024×1024 in its IHDR, and ends with a well-formed IEND chunk — then checks
the copy is byte-identical. No network, no clock reads, no randomness: two
runs write the same bytes.

Run it with:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Files

- `main.py` — the entrypoint (copies `image.png` to `entry.png`)
- `image.png` — the front page
- `LICENSE` — MIT
- `.makefun/owner.json` — repository-owner claim file
