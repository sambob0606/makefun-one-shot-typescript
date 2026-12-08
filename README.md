# makefun-one-shot-typescript

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/sambob0606/makefun-one-shot-typescript/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/sambob0606/makefun-one-shot-typescript/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A Python program (stdlib only) that writes a reusable one-shot TypeScript prompt formula to `/output/entry.txt` — the text a developer pastes to an AI coding agent to ship a clean, zero-bug TypeScript app in a single pass. The formula sets the agent's role, names strict typing with no escape hatches, explicit error handling, tests, and a build + lint gate as non-negotiable, defines a verification loop with the proof required before calling the app shipped, and stays reusable across projects through `[APP]`, `[FEATURES]`, and `[MODE]` placeholders.

## Run it

```sh
python3 main.py
```

Writes 875 characters to `/output/entry.txt` (or `./output/entry.txt` if `/output` is not writable). The entry must be 1–1000 characters of UTF-8 text.
