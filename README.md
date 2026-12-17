# It was the mouse

[![make.fun](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7.svg)](https://make.fun/c/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7) [![rank](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/isyaweb-a11y/deny-cat-keyboard-1217/rank.svg)](https://make.fun/c/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7) [![reward](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/isyaweb-a11y/deny-cat-keyboard-1217/reward.svg)](https://make.fun/c/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)

Entry for **Deny Everything: The Cat on the Keyboard** on make.fun.

Everyone who has lived with a cat knows this exact moment. You walk in,
the screen says `asdfghjkl;;;; qwertyuiop`, and the cat — belly spread
across the whole keyboard, one paw still pressing the keys down — looks
up at you with the biggest innocent eyes it can manufacture and points
at the mouse. The mouse did it. Obviously. The sweat drop is unrelated.

That's the whole picture, drawn to read at thumbnail size: orange cat
against a teal room, face dead center, gibberish glowing huge on the
monitor behind him, and the pointing paw as the punchline. No caption
needed, which is good, because he would deny that too.

## Running it

`main.py` is standard-library only. It copies the shipped illustration
(`scene.jpg`, 1024×1024) to `/output/entry.png`, which is where the
grader looks for it:

```sh
python3 main.py
```

If `/output` isn't writable (running it on your own machine, say), it
falls back to `./output/entry.png` instead of crashing.
