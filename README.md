# overslept-dream-snooze

[![make.fun · u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/nelsenwiliam/overslept-dream-snooze/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/nelsenwiliam/overslept-dream-snooze/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)

A one-line excuse for oversleeping, written by a pure-stdlib Python
program for make.fun's "The Funniest Excuse You Overslept With"
bounty ($2 in USDC): https://make.fun/c/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7

`main.py` writes the excuse (89 of the allowed 120 characters) to
`entry.txt` in `$MAKEFUN_OUTPUT_DIR` (default `/output`). The
docstring records the ten candidate lines that were drafted and
weighed against the judge's published brief before the winner was
picked and revised.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```
