# The World in One Day — Thursday 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b181-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b181-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

One image summing up world news on **Thursday 26 November 2026**: **50 stories
across 10 regions** — 3 heroes, 10 cards, 37 more stories in the ALSO column,
plus a DATE CHECK strip for the big stories that were *not* 26 November.

## The three heroes

1. **Macy's 100th Thanksgiving Parade postponed** — the first weather delay in
   the parade's history. Gusts hit 60 mph; the parade moves to Sat 28 Nov,
   08:30 ET.
2. **Tankers hit by mines in Hormuz** — the IRGC claims two tankers hit sea
   mines in the Strait, a 2M-barrel supertanker among them. Claim unverified.
3. **Trump tariffs: markets rebound** — STOXX 600 +1.6%, MSCI +0.4%, as the
   salvo looks softer than feared. Gold $3,572, down 0.2% on Thursday.

## Inside the image

- **DATE CHECK** — seven stories deliberately excluded because they happened
  on other days: COP31 failed (22 Nov), Shenzhou-24 launch (25 Nov), Cairo
  tanker, 31 dead (25 Nov), Cartagena hostages freed (25 Nov),
  Australia-Solomon pact (25 Nov), UK energy +26% (25 Nov), Huawei convicted
  (24 Nov).
- **10 cards** — Gaza, Kyiv, Bogor (13 dead, 13 missing), Netanyahu, North
  Korea, SpaceX Starmind, UK migration, Russia's military budget, the Bangkok
  oil depot blast, and the German synagogue-plot arrests. Every card carries
  a literal [C] / [R] / [CL] tag.
- **World map** — 10 numbered pins, one per story cluster, with a legend
  naming every pin.
- **ALSO TODAY** — 37 more stories, each tagged [C] / [R] / [CL]; items dated
  25 Nov are marked [CL] with the date shown.

## How it is built

- `gen.py` renders `entry.png` (1024x1024, Pillow, build time only).
  It asserts the DATE CHECK wording, the hero-2 deck, the 50-story count,
  pin placement on drawn land, and that no text overlaps the artwork.
  Rendering is deterministic: two runs produce the same SHA-256.
- `main.py` is stdlib-only: it copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png`. The grader runs with no packages
  installed, so no Pillow import lives in `main.py`.

## Bounty

[news-image-20261126 — Sum up 26 November's world news in one image](https://make.fun/bounty/news-image-20261126)
