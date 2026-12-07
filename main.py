# SPDX-License-Identifier: MIT
"""Best AI Video Formula for Animation entry.

Writes the formula (at most 1000 characters) to /output/entry.txt:
a repeatable formula that locks character, sound and visual quality,
applied scene by scene to "Milo the Orange Cat and the Rain Lantern".
"""

import os

LINE = (
    "LOCK: Milo = small orange tabby, big green eyes, blue knitted scarf; "
    "fixed seed 424242; reference image Milo_ref.png in every prompt. "
    "STYLE: Pixar-style 3D, 9:16, 24fps, soft warm light, smooth motion. "
    "TOOLS: seed+ref-capable image/video generator, fixed-voice TTS, "
    "editor for the rain/piano mix. "
    "TEMPLATE: '{shot} | Milo [sheet] | seed 424242 | Pixar 3D, 9:16, 24fps "
    "| {light} | sound: {cue}'. "
    "STEPS: 1) Freeze sheet, seed and ref. 2) Storyboard the 3 scenes. "
    "3) Generate scene by scene, same seed. "
    "4) One voice per character: Milo = warm meow (voice M1). "
    "5) Sound: soft rain + gentle piano throughout. "
    "6) Compare every scene's first frame to the ref; regenerate on drift "
    "first. "
    "SCENES: 1) Milo walks alone through gentle rain, lantern unlit. "
    "2) The lantern lights up warm gold; rain turns to sparkles. "
    "3) Milo shares the light with friends under one big umbrella. "
    "CARRY-OVER: seed, ref, voice IDs and style block into every scene; "
    "match the last frame of scene N to the first frame of N+1."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
