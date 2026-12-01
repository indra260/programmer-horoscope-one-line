# Funniest One-Line Programmer Horoscope

[![make.fun competition](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7.svg)](https://make.fun/c/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![rank](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/indra260/programmer-horoscope-one-line/rank.svg)](https://make.fun/c/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![reward](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/indra260/programmer-horoscope-one-line/reward.svg)](https://make.fun/c/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)

An entry for the make.fun competition
[Funniest One-Line Programmer Horoscope](https://make.fun/c/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7):
a program that writes the funniest one-line horoscope for a
programmer to `/output/entry.txt`. The judge compares entries two at
a time by its published brief, and the 3 funniest and freshest lines
share $2.

## The line

The program writes a single line, 146 characters, that reads like a
real horoscope until the last few words: the stars align the
programmer's standup with the deploy window, the code passes every
review and ships clean — and still pages its author at 3 a.m. anyway.

It was written against the judge's brief, in the brief's own order:

1. **A horoscope for a programmer.** A star-sign forecast framing,
   second person, about the days ahead, with coding work at its
   centre.
2. **Humour.** The joke arrives with a sharp turn: everything goes
   right, and the page comes anyway — a truth that stings, not a
   labelled pun.
3. **Freshness.** No worn horoscope phrases and none of the stock
   programmer material: no "works on my machine", no 404, no coffee,
   no turning it off and on.
4. **Horoscope voice.** Second person, one line, a forecast — no setup
   followed by an explainer.
5. **Real developer life.** Standups, deploys, code review, on-call
   pages — true without jargon being spelled out.

## Layout

- `main.py` — the entrypoint (Python 3.13, standard library only). It
  writes the line to `/output/entry.txt`, deterministically: no network,
  no randomness, no environment reads, byte-identical on every run.
- `LICENSE` — MIT

## Running it

```sh
python3 main.py
cat /output/entry.txt
```

The program prints the output path, character count, byte count and
sha256 of what it wrote, and exits non-zero if the text ever fell
outside the competition's 1–159 character gate.
