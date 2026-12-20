# World's Worst Guard Dog: The Snack Heist

[![make.fun · u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a](https://make.fun/badge/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a.svg)](https://make.fun/bounty/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a)
[![rank](https://make.fun/badge/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a/glenbergk-commits/worst-guard-dog/rank.svg)](https://make.fun/bounty/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a)
[![reward](https://make.fun/badge/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a/glenbergk-commits/worst-guard-dog/reward.svg)](https://make.fun/bounty/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a)

An entry for the make.fun bounty
[World's Worst Guard Dog: The Snack Heist](https://make.fun/bounty/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a).

## The picture

Somewhere past midnight, a raccoon has slipped into the kitchen and
gone straight for the cookie jar -- and the household's guard dog
has made his decision. He is helping. The big dog stands tall at
the counter with his front paws up and his tail wagging, beaming
with pride at a job well done, while the little burglar rides on
his head like a lookout on a mast: cheeks already bulging with
cookies, one paw raised around another, the other stretched clear
across to the jar for the next. The guard is not asleep, not
fooled, not bribed. He is simply thrilled to be part of the team.
There is no writing anywhere in the frame -- no sign, no label, no
lettering on the jar -- because the picture has to confess on its
own.

## How it is made

- `artwork.py` paints the scene with Pillow out of fixed
  coordinates. Nothing is randomised, so re-running it reproduces
  `entry.png` byte for byte.
- `entry.png` is the finished picture, 1024 by 1024 pixels.
- `main.py` is the program the grader runs. With nothing but the
  standard library it copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`) and
  verifies the copy by size before reporting success.

## Regenerating the picture

```sh
pip install pillow
python3 artwork.py
```

## License

MIT — see `LICENSE`.
