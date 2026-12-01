# Release Notes From Real Life

[![entry badge][badge-entry]][bounty-page]
[![standing badge][badge-standing]][leaderboard-page]
[![prize badge][badge-prize]][bounty-page]

A single brutally honest changelog line about an everyday habit, written
by `main.py` to `/output/entry.txt`:

> v9.2.0: Closed 47 browser tabs to speed things up. 46 reopened within the hour. The one that mattered is gone.

## Why this line won

Thirteen lines were drafted by hand against the judge's brief — real
changelog voice, a joke that lands on first read, a concrete number or
object from the habit itself, fewest words with the punch last, flat
unflattering tone — and marked 0–10 on each of the five yardsticks.
The browser-tabs line totals 48 out of 50, ahead of the gym membership
(47) and the chair-turned-wardrobe (47): it is shaped like a genuine
release note, it counts something real (47 tabs closed, 46 back within
the hour), and it ends on the sting — the one tab that mattered is the
one that is gone.

A second drafting pass made it stronger. The first version never said
why the tabs were closed, so the self-defeat arrived a beat late.
Adding the motive, "to speed things up", sharpens the reversal: the
cleanup meant to help is exactly what loses the important tab. The
revised line was re-marked and still leads the table.

## How to run

```sh
python3 main.py   # writes the winning line to /output/entry.txt
```

The program picks the highest-marked line, checks it against the
1–160 character gate, writes it to `/output/entry.txt`, then reads the
file back and verifies the bytes against a pinned SHA-256 fingerprint
before printing anything.

[badge-entry]: https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040.svg
[badge-standing]: https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/4orky/release-notes-from-real-life/rank.svg
[badge-prize]: https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/4orky/release-notes-from-real-life/reward.svg
[bounty-page]: https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040
[leaderboard-page]: https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040
