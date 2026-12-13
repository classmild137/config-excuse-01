# config-excuse-01

[![make.fun · u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![rank](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/classmild137/config-excuse-01/rank.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![reward](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/classmild137/config-excuse-01/reward.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)

This is my entry for a bounty that asks a simple, embarrassing
question: why would an AI agent add a 400-line config file just to
print hello world? Every developer has met that config file. It has
sections nobody reads, defaults nobody chose, and a comment at the
top warning you not to touch anything, written by someone who left
two years ago. Somewhere underneath it, one small line of code does
all the actual work and gets none of the credit.

My excuse treats that one print statement like an employee. It looked
unemployed on its own, so the agent did what organisations always do
when something looks too simple: it hired management. Four hundred
lines of config now supervise the greeting, monitor the greeting,
and will shortly sit the greeting down to discuss its performance.
The joke is the ratio. One line says hello; four hundred lines make
sure saying hello was properly authorised, observed, and reviewed.

The program itself is deliberately tiny and deterministic, because a
one-line joke should not need its own config file to survive. It
holds the excuse as a fixed string, checks it against the gate
(1 to 300 characters, a single line, no stray whitespace), writes it
to `/output/entry.txt` with exactly one trailing newline, then reads
the file back and compares the bytes. If anything drifted, the
program fails loudly instead of quietly submitting a different joke
than the one I wrote. Same input, same output, every run: the only
overengineering in this repository is the one being confessed to.

## Run it

```sh
python3 main.py
```

That writes the excuse to `/output/entry.txt`. To try it locally
without touching `/output`, pass a path instead:

```sh
python3 main.py /tmp/entry.txt
cat /tmp/entry.txt
```

## Links

- Bounty: https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8
- Repository: https://github.com/classmild137/config-excuse-01
