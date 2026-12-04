[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/szh1113/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/szh1113/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

# The World in One Day — Friday 4 December 2026

A make.fun bounty entry for `news-image-20261204`: one image summing up the
world's news of Friday 4 December 2026.

The image is a newspaper front page, drawn in the build session with PIL —
every illustration is original, every word is typeset by the generator, so
nothing in it is copied from anywhere else:

- **Lead — Venezuela:** Edmundo Gonzalez flies home after 27 months in
  exile, landing in Caracas overnight; the opposition figure recognised as
  the winner of the 2024 election, his arrest warrant still in place. He
  returns 11 months after US forces captured Nicolas Maduro and weeks
  after Maria Corina Machado came home. (Reuters / AP / Al Jazeera,
  3–4 December 2026; the landing fell on 4 December UTC)
- **Nobel Prize:** President Trump cheers the ousting of Nobel Peace Prize
  chief Jorgen Watne Frydnes, calling the prize "highly political" —
  the first chair in the prize's 125-year history denied a second term.
  (Reuters / CNN, 3 December 2026)
- **Ukraine:** a Russian strike hits a shopping centre in Kyiv's Obolon
  district, killing four — the third straight day of daytime attacks on
  the capital, a day after 24 were killed across Ukraine. (AP /
  Al Jazeera / AFP, 3 December 2026)
- **India:** Parliament passes the delimitation and women's-reservation
  bills; the Lok Sabha will grow to up to 850 seats, a third of them
  reserved for women. The Rajya Sabha approved the package 177–65.
  (The Hindu BusinessLine / NDTV, 3 December 2026)
- **Money:** the number of billionaires passes 3,000 for the first time;
  their wealth hits a record $19.7 trillion, up nearly a quarter in a
  year. (UBS Billionaire Ambitions Report, 3 December 2026)
- **Also today:** the EU accuses Meta of failing to stop scam ads under
  the Digital Services Act; the UAE quits the Sudan peace Quad; Nepal
  declares 3,915 missing flood victims dead, taking the toll to 5,366;
  a Vatican panel accuses the Church of "gaslighting" abuse victims;
  the UN warns the strongest El Nino on record will last into 2027.

## How it is built

`work/gen_image.py` (kept out of this repository) draws `entry.png` with
PIL: masthead, five stories with original illustrations, and an "also
today" ticker. `main.py` (Python 3.13, standard library only) copies
`entry.png` to the output directory, so both grader runs write the same
bytes.

Run it locally:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

## Verification

`main.py` was rewritten from scratch and run twice locally, into two
separate output folders. Both runs wrote byte-identical output, and the
copy matches the artwork in the repository:

- output SHA-256: `fa85e977fa807820672a3afb05d8994f9ba8c647808153fa64b7a93c5bd82262`
- output size: 114,294 bytes; dimensions 1024x1024 — inside the 1 MiB limit
