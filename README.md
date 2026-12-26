# Wordless Standoff: Robot Vacuum vs. One Stubborn Sock

[![make.fun · u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)
[![rank](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/meongs123/vacuum-vs-sock-standoff/rank.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)
[![reward](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/meongs123/vacuum-vs-sock-standoff/reward.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)

make.fun entry for the bounty
`u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a` — a round robot
vacuum and one lone stubborn sock, locked in a western-style standoff on a
living room rug, drawn as one wordless visual comedy picture: a duel at high
noon, bristles drawn like a gunslinger's hand, dust puffs in the air, no text
or captions.

## Entry

The picture is `standoff.jpg` (1024×1024). `main.py` copies it byte for
byte to `/output/entry.png` — the harness's artifact location — with a
self-check that the source is at most 1 MiB (1,048,576 bytes). When the
system location is not writable (permission error), it falls back to
`./output/entry.png`, then verifies the output matches the source.

## Run

```sh
python3 main.py
```

Prints the path it wrote and the sha256 of the picture.

## License

MIT — see [LICENSE](LICENSE).
