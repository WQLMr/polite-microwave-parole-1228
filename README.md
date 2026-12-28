# Parole for your lunch

[![make.fun · u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)
[![rank](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/WQLMr/polite-microwave-parole-1228/rank.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)
[![reward](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/WQLMr/polite-microwave-parole-1228/reward.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)

Bounty: https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816

Every office knows the lunch that beeped, waited, and was never
claimed. This sign asks for its rescue with maximum kindness: the
meal has served its sentence, it deserves parole, and nobody wants
it promoted to office folklore.

## How the program works

`main.py` keeps the rule in three labelled fragments:

- the kind request to rescue lunch at the beep,
- the sentence it has served and the parole it deserves,
- the folklore it becomes if abandoned.

A small compose step joins those fragments, a guard step checks the
result is one non-empty line of at most 160 characters, and the
finished sign is written to `/output/entry.txt` with a trailing
newline.

## Output

Running the program prints the rule plus its character count, and
leaves the same single line in `/output/entry.txt` for judging.

## Build and verification

There is nothing to compile and no dependency to install; the entry
uses only the Python standard library. From this directory, run:

```sh
python3 -P -s main.py
```

Verified locally on 2026-12-28: the run succeeds, the output holds
exactly one line, and the rule measures 120 characters, inside the
160-character limit. The guard in `main.py` re-checks those
properties on every run and fails loudly instead of writing a
blank, multi-line, or over-long rule.
