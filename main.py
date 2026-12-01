# Release Notes From Real Life — make.fun bounty
# u-mgwals-release-notes-from-real-life-d5b2f040
#
# The program writes one changelog line (1-160 characters) to
# /output/entry.txt: a brutally honest release note for an everyday
# habit or minor life bug.
#
# Candidates were hand-drafted against the judge's brief, in order of
# weight:
#   1. reads as a real one-line changelog / release note about an
#      everyday habit or minor life bug (a line off that subject loses
#      to any line on it)
#   2. lands a real joke or twist the reader gets on the first pass
#   3. names a concrete moment, object, sound or number from the habit
#      itself, so the joke fits this habit and no other
#   4. cuts to the point in the fewest words, funniest phrase last,
#      never explains the joke
#   5. sounds like a real release note: flat, factual, unflattering,
#      no motivational uplift or self-help tone
# Changelog vocabulary, version numbers and invented bug IDs sharpen a
# line. Each candidate carries a hand-scored craft score (0-10 per
# criterion, summed below); selection is deterministic: highest score
# wins, ties go to the shorter text. The output is byte-identical on
# every run.

CANDIDATES = [
    # score: changelog 10, joke 9, concrete 9, brevity 9, tone 10 = 47
    ("v2.4.1: Snooze pressed 7 times before 07:00. Root cause: the "
     "user. Fix deferred indefinitely.",
     47),
    # score: changelog 9, joke 8, concrete 8, brevity 8, tone 9 = 42
    ("v1.3.0: Fixed bug where opening the fridge at midnight added "
     "nothing. Known issue: user still checks twice.",
     42),
    # REVISED (second pass): the first draft gave no motive for closing
    # the tabs, so the self-defeat landed a beat late. Adding the motive
    # ("to speed things up") makes the reversal — 46 reopened within the
    # hour — land harder, while the funniest phrase still closes the line.
    # Re-scored after revision: changelog 10, joke 10, concrete 10,
    # brevity 8, tone 10 = 48; still the highest score in the list.
    ("v9.2.0: Closed 47 browser tabs to speed things up. 46 reopened "
     "within the hour. The one that mattered is gone.",
     48),
    # score: changelog 9, joke 9, concrete 9, brevity 9, tone 9 = 45
    ("v0.9.8: Just one episode now correctly logs 4 episodes and "
     "2 a.m. as expected behaviour.",
     45),
    # score: changelog 9, joke 9, concrete 7, brevity 8, tone 10 = 43
    ("v1.0.3: Houseplant watered on schedule for the first time since "
     "purchase. Plant suspicious. Monitoring continues.",
     43),
    # score: changelog 9, joke 8, concrete 8, brevity 8, tone 9 = 42
    ("v3.1.0: Password reset for the third time this week. Security "
     "answer changed to something the user will also forget.",
     42),
    # score: changelog 10, joke 9, concrete 10, brevity 9, tone 10 = 47
    ("v0.0.2: Running shoes worn 214 days, run 0 times. Renamed to "
     "walking shoes. No further action.",
     47),
    # score: changelog 10, joke 9, concrete 9, brevity 8, tone 9 = 45
    ("v4.0.0: Removed reply later from inbox. 312 unread messages now "
     "officially a feature, not a bug.",
     45),
    # score: changelog 9, joke 9, concrete 8, brevity 8, tone 9 = 43
    ("v1.7.2: Fixed alarm set for 6 a.m. going off at 6 a.m. User has "
     "filed this as a defect three mornings running.",
     43),
    # score: changelog 9, joke 8, concrete 7, brevity 9, tone 9 = 42
    ("v1.1.1: Dishwasher loaded correctly for the first time. "
     "Regression expected by Thursday.",
     42),
    # score: changelog 10, joke 9, concrete 9, brevity 8, tone 10 = 46
    ("v0.3.0: Treadmill now holds 4 coats, 2 bags and 1 drying rack. "
     "Running feature removed in a previous release.",
     46),
    # score: changelog 8, joke 7, concrete 7, brevity 9, tone 9 = 40
    ("v2.0.0: Morning coffee now brewed before the user is awake. "
     "Known issue: user still not awake.",
     40),
]

# The gate requires 1-160 characters of non-whitespace UTF-8 text,
# a single line, formatted as a changelog entry.


def pick(candidates):
    best = None
    for text, score in candidates:
        assert 1 <= len(text) <= 160, f"candidate over gate: {len(text)} chars"
        assert text.strip(), "candidate is blank"
        assert "\n" not in text, "candidate must be a single line"
        key = (score, -len(text))  # highest score, then shortest
        if best is None or key > best[0]:
            best = (key, text)
    return best[1]


def main():
    line = pick(CANDIDATES)
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Verify what landed on disk: byte-identical to the chosen line, one
    # line only, inside the 1-160 character gate. A mismatch here means
    # the program failed loudly instead of submitting a wrong entry.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == line, "entry.txt differs from the chosen line"
    assert "\n" not in written, "entry must be a single line"
    assert 1 <= len(written) <= 160, f"entry over gate: {len(written)} chars"
    print(f"{line} ({len(written)} chars)")


if __name__ == "__main__":
    main()

