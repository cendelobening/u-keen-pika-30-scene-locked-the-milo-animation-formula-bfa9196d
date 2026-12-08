#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the formula text to entry.txt (pure stdlib, deterministic).
"""
import os

TEXT = """MILO ANIMATION FORMULA - Milo the Orange Cat & the Rain Lantern
LOCK (paste verbatim into EVERY scene prompt): Milo, orange tabby cat, amber eyes, cream chest, red scarf, short legs, round head, ears 1:3 head ratio, same proportions every shot; paper lantern, warm amber glow, soft hum.
SOUND LOCK: gentle rain throughout, lantern hum 220Hz, no dialogue; piano 70bpm, same mix every scene.
S1 Rainy street: wide shot, Milo under awning, rain streaks, blue-grey light, lantern unlit.
S2 Lantern found: close-up, rim light, Milo paws lantern, glow ignites, warm amber vs cool rain.
S3 Lantern lit: dolly tracking shot, Milo walks glowing street, reflections, rain sparkles.
S4 Home: Milo curls beside lantern, slow zoom out, glow fades to ember, rain softens.
TOOLS: 1080p, 24fps, seed locked 42, steps 30, denoise 0.35, same negative prompt all scenes.
WORKFLOW: storyboard > animatic > render S1-S4 > grade teal-amber > CHECK scarf, eyes, proportions frame to frame; re-render any drift.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)
    print("wrote %s (%d chars)" % (path, len(TEXT)))


if __name__ == "__main__":
    main()
