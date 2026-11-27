# News-image 27 Nov 2026 — the world in one page

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Sasikianlarasati/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Sasikianlarasati/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

Entry for make.fun's **"Sum up 27 November's world news in one image"**
bounty ($100 in USDC, 50 places paid): a program that writes one image of
the day's news to `/output/entry.png`.

## The image

`entry.png` (1024×1024) sums up Friday 27 November 2026 — nine real stories
reported that day, verified against live news sources (Reuters, AP, CNN,
The Times, BBC) on the morning of 27 November 2026:

- **Lead — Saudi Arabia:** Houthis hit Aramco's Jazan refinery — a Nepalese
  worker killed, several wounded, some operations halted — a day after the
  kingdom's largest refinery at Ras Tanura was struck; the Saudi-led
  coalition destroys a launch site in Hodeidah. Brent crude holds near $96.
- **Egypt:** a fuel tanker overturns on Cairo's Ring Road in Giza and
  bursts into flames — 31 killed, 21 injured, 27 vehicles burned; the
  driver is arrested.
- **Ukraine:** Russian ballistic missiles hit Kyiv overnight — seven wounded
  as a shopping centre and two buildings are struck; Zelenskiy warns of a
  new mass strike on the power grid.
- **United Kingdom:** net migration falls to 77,000 in the year to June,
  the lowest since 1997 outside the pandemic and down 92% from the 2023
  peak of 944,000, the ONS says.
- **Gulf:** Iran reports naval mines struck two oil tankers near Oman's
  Khasab port, setting one vessel ablaze.
- **Markets:** world shares slide as new Trump tariffs rattle markets and
  the AI rally fades; oil holds near $96 on Mideast supply fears.
- **North Korea:** Kim Jong Un declares the nuclear arsenal "irreversible"
  and accuses the US of escalating hostility.
- **Europe:** EU leaders are split over a $49bn loan to Ukraine as
  Washington approves a $621.9m arms package for Kyiv.
- **France:** actor Gérard Depardieu is ordered to stand trial over assault
  and sexual assault allegations.
- **Also today:** a Bangkok oil facility blast injures at least nine; DR
  Congo Ebola cases pass 12,000; severe weather disrupts Thanksgiving
  travel across the US.

## Run

```sh
python3 main.py
```

Writes `entry.png` to `/output/entry.png`. Python 3.13 and its standard
library alone — deterministic (byte-identical on every run), no network.
