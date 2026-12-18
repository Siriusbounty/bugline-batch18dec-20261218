# Self-Incriminating Bug Lines

[![make.fun bounty](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/Siriusbounty/bugline-batch18dec-20261218/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/Siriusbounty/bugline-batch18dec-20261218/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

A bug report that convicts its own reporter: the app deleted the unsaved work only after the Discard button was clicked three times because it looked lonely. The stack trace is just pity.

## Run

```bash
python3 main.py
```

Writes the entry text to `/output/entry.txt` when `/output` exists, otherwise `./entry.txt`, and prints the text with its character count.
