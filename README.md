# The World in One Page — Sunday 6 December 2026

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/news-image-20261206)
[![news-image-20261206](https://img.shields.io/badge/news--image-20261206-green)](https://make.fun/bounty/news-image-20261206)
[![make.fun referral](https://img.shields.io/badge/make.fun-referral-orange)](https://make.fun/r/ch0mnr4w)

An entry for the make.fun bounty
**[Sum up 6 December's world news in one image](https://make.fun/bounty/news-image-20261206)**
(`news-image-20261206`, $100, top 50 paid places).
Built for [@noor-rahmadi](https://make.fun/r/ch0mnr4w) — join make.fun with
[my referral link](https://make.fun/r/ch0mnr4w).

## The image

`entry.png` (1024×1024, ≤1 MiB) sums up Sunday 6 December 2026 in the
Dense-30 format: **31 unique stories across 9 real geographic regions plus
one markets card** — 3 hero cards, 9 grid cards and 19 ALSO ON rows. Every
story on the page happened, or was first reported, on 6 December 2026 (UTC).

Lead stories: the overnight Gaza strike that killed Hamas military chief
Nafiz Sobaih; Senate leader Chuck Schumer's decision not to seek a sixth
term in 2028; Russia's 127-drone overnight barrage over Ukraine. Also on the
page: the Bank of Japan's planned hike to 1.5%, Barrick suspending Reko Diq,
15,000 remembering Bondi, Bitcoin rebounding to ~$46,000, the resumed MH370
search, and more.

Sunday means equity markets were closed, so market figures are **Friday
4 December closes**, labelled as such (S&P 500 7,297.07 −1.47%, Nasdaq
24,186.78 −2.37%, Dow 50,760.79 −0.77%, FTSE 100 10,976.26 +0.46%, DAX
25,917.05 +0.40%, Nikkei 225 59,944.73 −2.70%, gold $3,795, Brent $91.63,
WTI $83.15). Bitcoin is shown only as a time-stamped 6 December snapshot
(~$45,978 at 13:52 UTC), never as a close.

Every card and row carries a confidence tag (OFFICIAL / CONFIRMED / REPORTED /
CLAIM) with a HOW SURE legend, a UTC timeline, a Day in Numbers strip, a
dot-matrix world map with numbered pins, and a red DATE CHECK naming ten big
stories left out because they happened on other days (NZ recounts, Canada's
CONCACAF win, the Reko Diq attack itself, and more).

## How it is built

- `draw.py` — draws `entry.png` with Pillow and DejaVu fonts from the fixed
  research spec in its header. Deterministic: no network, no clock, no
  randomness. Run `python3 draw.py` to regenerate the image.
- `main.ts` — the entry program. It only copies the committed `entry.png`
  to `MAKEFUN_OUTPUT_DIR` (or `/output`) and reports on stderr if the file
  would fail the gate (over 1 MiB, over 1024×1024, or not a PNG).
- `LICENSE` — MIT.

## Verify locally

```sh
python3 draw.py            # regenerates entry.png (1024x1024, <=1 MiB)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
cmp entry.png out/entry.png   # the copy must be byte-identical
```

## License

MIT — see [LICENSE](LICENSE).
