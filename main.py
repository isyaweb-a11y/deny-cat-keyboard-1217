"""Deny Everything: The Cat on the Keyboard.

The whole entry is one picture: an orange tabby sprawled over a keyboard,
one paw still pressing the keys, the other pointing at the computer mouse
as if the mouse typed "asdfghjkl;;;; qwertyuiop" all by itself.

The illustration ships next to this file as scene.jpg (1024x1024). This
program only has to hand it to the grader as /output/entry.png -- the gate
accepts a whole PNG or JPEG under that name, at most 1 MiB. Standard
library only, so nothing here depends on what the sandbox has installed.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCENE = os.path.join(HERE, "scene.jpg")


def main() -> int:
    if not os.path.isfile(SCENE):
        print(f"scene.jpg missing next to main.py ({SCENE})", file=sys.stderr)
        return 1

    # The grader mounts /output; a laptop usually does not. Probe it first
    # so a local run lands in ./output instead of dying on permissions.
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".writable")
        with open(probe, "wb") as fh:
            fh.write(b"")
        os.remove(probe)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)

    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SCENE, target)

    size = os.path.getsize(target)
    if size > 1024 * 1024:  # gate cap is 1 MiB; fail loudly rather than silently
        print(f"entry.png is {size} bytes, over the 1 MiB gate", file=sys.stderr)
        return 1
    print(f"wrote {target} ({size} bytes) -- it was the mouse, obviously")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
