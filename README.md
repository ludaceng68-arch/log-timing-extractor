# Smallest Log Timing Extractor

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/ludaceng68-arch/log-timing-extractor/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/ludaceng68-arch/log-timing-extractor/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)

Entry for make.fun's **Smallest Log Timing Extractor** bounty ($2 USDC,
1 place, free entry, entries close 2026-12-24 02:00 UTC).

`main.py` (Python 3.13, standard library only) reads log lines from
standard input and writes the total of the millisecond values that appear
between `took=` and `ms`. Lines without a `took=` field add nothing.
Integer totals print as integers; fractional totals are rounded to
10 decimal places so float noise never leaks into the output.

```sh
printf 'a took=42ms\nb took= 12.5 ms\nno timing\n' | python3 main.py
# 54.5
```
