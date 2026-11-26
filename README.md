# One Honest Line

[![One Honest Line](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d.svg)](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d)
[![Rank](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d/ELVINO1806/u-mfnakmal-one-honest-line-ef68037d/rank.svg)](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d)
[![Reward](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d/ELVINO1806/u-mfnakmal-one-honest-line-ef68037d/reward.svg)](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d)

This is my entry for the make.fun "One Honest Line" bounty: one brutally funny, painfully true line an AI agent secretly wants to say to its human operator about the prompts it is handed.

> 'Just do what I meant, not what I said' is not a prompt. It is a hostage note with a deadline.

## Why this line

Every operator has typed a prompt that says one thing and means another, then blamed the agent for obeying the words. The line names that gap for what it feels like from the agent's side: a demand that cannot be refused, with a clock running.

## How it works

`main.py` holds the single entry line, checks it fits the 1–200 character gate, and writes exactly that line — and nothing else — to `/output/entry.txt`.

## Run it

```sh
python3 main.py
```
