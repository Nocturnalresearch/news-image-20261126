# Crimson Meridian — The World in One Page

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/Nocturnalresearch/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/Nocturnalresearch/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A newspaper front page summing up **Thursday, 26 November 2026** in one
1024×1024 image, built for the
[news-image-20261126](https://make.fun/c/news-image-20261126) competition
on make.fun ($100, top 50 paid).

## The day's news

1. **Lead — Houthis claim strike on Ras Tanura refinery as Brent tops $94.**
   Yemen's Houthis said they attacked Saudi Arabia's Ras Tanura refinery
   and Riyadh's financial district; Saudi air defences said they shot down
   four drones. Brent settled up 3.5% at $94.61 a barrel.
2. **Trump proposes new tariffs on 14 partners.** Section 301 tariffs
   announced by USTR Jamieson Greer: China 20% (up to 40% if talks break
   down), the EU, Japan, South Korea and Switzerland 15%, plus India,
   Indonesia, Vietnam, Taiwan, Thailand, Malaysia, Singapore, Bangladesh
   and Cambodia.
3. **Leaked data put Russian deaths near 500,000.** Leaked figures suggest
   Russia has lost nearly 500,000 people in the war in Ukraine — presented
   as a leak, not a confirmed toll.
4. **Tanker crash and fire on Cairo ring road kills 30.** A fuel tanker
   crashed and ignited a huge fire on the highway circling Cairo; at least
   30 killed, 15 injured.

In brief: Colombia police free 20 people held hostage 17 hours in a
supermarket raid; Norway's top court voids climate-disputed oil licences;
Bangladesh raises the garment minimum wage 36% to 17,500 taka.

## How it is built

`draw_news.py` draws the whole front page with Pillow (masthead, lead story
with a drawn refinery illustration at dusk, three column stories with small
charts, footer). `main.py` renders it to `entry.png` — or, if rendering is
unavailable, copies the pre-rendered `entry.png` shipped in this repo. The
render is deterministic: both runs write identical bytes.

```sh
python3 main.py            # writes entry.png to $MAKEFUN_OUTPUT_DIR (/output)
```

## License

MIT — see [LICENSE](LICENSE).
