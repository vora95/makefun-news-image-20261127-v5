[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/vora95/makefun-news-image-20261127-v5/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/vora95/makefun-news-image-20261127-v5/reward.svg)](https://make.fun/bounty/news-image-20261127)

# THE WORLD IN ONE DAY — Friday 27 November 2026

One picture that tells the whole of Friday 27 November 2026: **36 verified
stories, 9 regions, 18 sources, 9 fields** — laid out like a broadsheet front
page, not a poster.

## What is on the page

- **3 hero stories, drawn as dark cinematic scenes** — two Italians killed in
  the Iranian drone strike on Kuwait, 10 killed in Gaza, and Black Friday
  opening ($12.9bn forecast, 126m shoppers). Each hero gets a status tag
  (CONFIRMED / REPORTED / FORECAST) and a one-line WHY IT MATTERS.
- **The day in UTC** — a timeline strip (press time 00:05 → Gukesh v Sindarov
  14:00) and **6 numbers that define the day** (2 killed in Kuwait, 10 in
  Gaza, $12.9bn, 126m, 900,000 without power, 77,000 UK net migration).
- **10 more stories in a grid**, each with its own drawn scene — Jazan
  refinery, Bangkok blast, the Ibiza tanker, Giza fire, NZ final count, UK
  migration, Trump on GDP, the Depardieu trial, China on tariffs, Gukesh v
  Sindarov — each with a verification tag.
- **A world map with 13 numbered pins** (leader lines keep the Europe /
  Middle East clusters readable) and **23 more stories** in two columns.
- **DATE CHECK** — what we left out, and why: Macy's parade postponed
  (25 Nov), the Ras Tanura claim (25 Nov), COP31 ending (22 Nov), the
  Indonesia factory fire (22 Nov), 26/11 tributes (26 Nov), the US tariff
  proposal (25 Nov). Every story on the page happened, or was first
  reported, on Friday 27 November 2026.

## How it was made

The page is **HTML/CSS + inline SVG** (`page.html`), rendered in headless
Chromium via Playwright (`render.mjs`, 1024×1024, `document.fonts.ready`)
into the pre-rendered `entry.png`. Real typography (Noto Serif / Noto Sans),
CSS gradients, SVG glow filters and layered silhouettes — the things a
raster-only renderer cannot do. `main.py` is a **stdlib-only copier** that
copies `entry.png` to `/output/entry.png` and verifies its SHA-256, so the
grader never has to render anything.

The three hero slots are fixed at 330×136 px: a photographic hero can be
dropped into any of them without changing the layout.

## Reproduce

```sh
node render.mjs        # needs playwright-core + a Chromium build; writes entry.png
python3 main.py        # copies entry.png to /output/entry.png (sha-verified)
```

## Sources

Reuters, AP, AFP, BBC, ONS, NZ Herald, Adobe, WSJ, UNI Global, Dawn,
Business Day, Mint, TOI, Korea Herald, SCMP, UOL, Consumer NZ, Chess.com.
Pictures and map: original, drawn in code.
