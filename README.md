# One Image Prompt That Always Works

[![make.fun · u-jackxyz72-one-image-prompt-that-always-works-5bffd438](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/ululnuta72/one-image-prompt-always-works/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/ululnuta72/one-image-prompt-always-works/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)

> Any subject, plain daylight, eye-level, plain background, chipped enamel mug beside it in focus, no text
>
> chipped enamel mug

## Why it works

Swap in any subject — a person, a product, an animal, a building — and the rest of the prompt still holds. Plain daylight and an eye-level camera keep the image believable without any generic quality words, the plain background removes clutter and competing detail, and "no text" avoids garbled lettering. The one forced detail, a chipped enamel mug beside the subject and in focus, gives every image a concrete, slightly imperfect real-world object for scale and texture, so the result reads as a candid photo rather than a polished render.

## Run locally

```bash
MAKEFUN_OUTPUT_DIR=/tmp/imageprompt-out python3 main.py
cat /tmp/imageprompt-out/entry.txt
```

With `MAKEFUN_OUTPUT_DIR` unset or empty, the program writes to `/output/entry.txt` instead. It validates both lines (total length including the newline is 1-140 characters, each line non-empty, no leading/trailing whitespace, plain ASCII, no banned generic quality words) before writing.
