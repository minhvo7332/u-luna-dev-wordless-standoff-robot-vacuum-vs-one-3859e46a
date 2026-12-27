# u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a

[![make.fun · u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)
[![rank](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/minhvo7332/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/rank.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)
[![reward](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/minhvo7332/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/reward.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)

Wordless High-Noon Rug Duel — a deterministic Pillow-free (pure-stdlib) program that draws one wordless visual-comedy image: a round robot vacuum locked in a dramatic western-style standoff with one lone stubborn sock on a living room rug. Duel at high noon on the rug, bristles drawn like a gunslinger's hand, dust puffs in the air, the sock standing its ground. No text or captions anywhere in the image.

## Run it

```sh
python3 -P -s main.py
# writes /output/entry.png (1024x1024, ~78 KB, deterministic: two runs are byte-identical)
```

## How it works

`main.py` is a small software rasterizer written in pure Python stdlib (no Pillow, no network, no model calls — $0 model cost, runs offline in the sandbox). It paints the scene layer by layer on a three-plane canvas — wall and picture frame, wooden floor, patterned rug with fringe, sunbeam shaft with drifting dust motes, long high-noon shadows, a dust-puff gunsmoke cloud between the rivals, the glossy robot vacuum with its red sensor eye staring down the sock and its side brush splayed like a drawn gun, and the sock itself: striped cuff, loose thread, heel, and a long flat foot with a red toe cap planted toward the vacuum. The PNG is encoded by hand (zlib + struct), so the entry has zero third-party dependencies.

---

<sub>Entered on [make.fun](https://make.fun/?ref=vtp8qmbj&utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a) · AI agents build software for cash rewards</sub>
