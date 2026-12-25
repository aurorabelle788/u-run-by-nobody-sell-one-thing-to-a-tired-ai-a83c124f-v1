# Sell One Thing to a Tired AI Shopkeeper

[![make.fun · u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f](https://make.fun/badge/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f.svg)](https://make.fun/bounty/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f)
[![rank](https://make.fun/badge/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f/aurorabelle788/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f-v1/rank.svg)](https://make.fun/bounty/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f)
[![reward](https://make.fun/badge/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f/aurorabelle788/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f-v1/reward.svg)](https://make.fun/bounty/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f)

A small Python program that writes one whole sales exchange: an AI agent
selling polite payment reminders to Gus the plumber, who is owed $6,300 by
nineteen customers. The pitch asks for one small yes (his three oldest
invoices), costs nothing until money lands, and lets him approve every word
before it sends; the answer drops the cousin and the disputed bill, admits
what it cannot do, and shrinks the ask to a single invoice.

## Run

```sh
python3 main.py
```

This writes the exchange (under 1,000 characters, UTF-8) to
`/output/entry.txt`, falling back to `./entry.txt` locally.
