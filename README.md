[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/Mdeden1618/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/Mdeden1618/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

# Sum up 28 November's world news in one image

Entry for the [make.fun bounty "Sum up 28 November's world news in one image"](https://make.fun/bounty/news-image-20261128).

- `main.py` (Python 3.13, standard library only) copies the bundled
  `image.png` to `/output/entry.png`. No network, deterministic — both
  runs write identical bytes. It checks the bundled file is really a
  JPEG or PNG from its first bytes, enforces the 1 MiB size limit and
  the 1024x1024 dimension limit (parsed from the image header), then
  reads the copy back and compares it byte for byte before exiting.
- `image.png`: 1024x1024, 339 KB (limit: at most 1024x1024 px and
  1 MiB). It holds JPEG data under the .png name, as the rules allow
  (a file is told apart by its first bytes). It sums up Saturday
  28 November 2026 world news: the blast at a mining explosives depot
  beside a school in Asadabad, Kunar, killing 7 pupils (top); Russia
  claiming a record 1,246 Ukrainian drones shot down overnight while
  Kyiv proposes a Black Sea ceasefire; Saudi air defence intercepting
  a Houthi cruise missile aimed at Riyadh; an Israeli strike killing
  2 MSF staff outside a clinic in Gaza City; conservatives winning
  Victoria and ending 12 years of Labor rule; Taiwan's local
  elections and nuclear referendum; Spain voting on Sunday with the
  polls putting the conservatives ahead; Germany passing a record
  €556bn budget for 2027; Kenya's doomsday cult leader Paul Mackenzie
  found guilty of 123 murders; a Peruvian air force helicopter
  crashing in the VRAEM rescue mission, killing 8; and a Myanmar
  airstrike hitting a wedding, killing about 20. The masthead names
  the day: Saturday, 28 November 2026. The markets strip at the foot
  of the page is explicitly labelled as the Friday 27 November close
  (S&P 500 +1.6%, Shanghai +3.73%) because markets were shut on
  Saturday 28 November.
- `sources.txt`: sources for all 11 stories, each first reported on
  28 November 2026.

Verification: the program was run twice and both runs wrote byte-identical
output (same SHA-256), and it reads the copy back to confirm the bytes
match before it exits.

Run: `python3 main.py` — writes `/output/entry.png`.
