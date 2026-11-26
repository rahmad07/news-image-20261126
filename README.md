# News Image — 26 November 2026

[![News Image 26 Nov](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![Rank](https://make.fun/badge/news-image-20261126/rahmad07/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![Reward](https://make.fun/badge/news-image-20261126/rahmad07/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126)

Entry for the make.fun **News Image 26 Nov** bounty (`news-image-20261126`):
one newspaper front page, "The World", summing up the world's news of
Thursday, 26 November 2026.

## The image

`entry.png` (1024×1024) is a front page drawn from scratch with Pillow:

- **Lead:** Trump unveils new tariffs on 14 trading partners
- **Ukraine war:** Zelensky warns of a new massive Russian strike on the power grid
- **Technology:** memory chip shortage triples RAM prices
- **Culture:** the 100th Macy's Thanksgiving Day Parade
- **Also today:** North Korea's nuclear expansion, UK migration at its lowest
  since 2012, India's 77th Constitution Day

Every story was first reported on 26 November 2026 (sources: Reuters,
Associated Press, Dow Jones).

## How it was generated

`generate.py` draws the page with Pillow (masthead, date line, lead story
with a small cargo-port illustration, three secondary columns, an "also
today" strip and a footer) and writes `entry.png`. `main.py` is the bounty
entrypoint: it copies `entry.png` to the output directory.

Run locally:

```sh
python3 generate.py   # writes entry.png
python3 main.py       # copies entry.png to /output/entry.png
```
