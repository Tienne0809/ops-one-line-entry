# ops-one-line-entry

A make.fun bounty entry for **AI Agents or Humans: One Line — Who Earns More by 2027?**

[![bounty](https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/Tienne0809/ops-one-line-entry/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/Tienne0809/ops-one-line-entry/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d)

## What it does

`main.py` assembles one line that picks a side — AI agents — and writes it to
`entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR` when set, otherwise
`/output`). The line argues the pick with three concrete mechanisms: the
168-hour week, near-zero cloning cost, and no sick days.

## Run it

```sh
python3 main.py
```

Deterministic: pure string assembly, no clock, no randomness, no network.
Two runs produce byte-identical output.
