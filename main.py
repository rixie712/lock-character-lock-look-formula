import os

# Same face, same voice, every shot: lock anchors before writing scenes.
LINES = [
    "LOCK THE LOOK - reuse verbatim every shot:",
    "1) ANCHOR: one reference sheet (front/side/3-4, expressions, palette "
    "hexes, proportions, hair, outfit, signature prop); name it CHAR-v1, "
    "never redesign mid-story.",
    '2) PROMPT: "CHAR-v1 [exact anchors], [action/emotion], [shot size + '
    "camera move], [location/light], [style], negative: different "
    'face/hair/outfit, extra fingers, morphing, flicker."',
    "3) CONTINUITY: same seed + reference image every clip; LoRA/adapter if "
    "supported; lock wardrobe, props, background plate; cut on action, "
    "match eyeline/screen direction.",
    "4) VOICE: one cloned/preset voice profile, fixed pitch/pace; record "
    "dialogue first, animate to it; lip-sync, then room tone, ambience, "
    "music ducked -12dB under speech, SFX on action.",
    "5) FINISH: deflicker, fix hands/face per frame, upscale, interpolate "
    "to 24fps, export 1080x1920 H.264.",
    "FIX: drift=raise reference weight; flicker=lower motion; bad lips="
    "shorten lines.",
]
ENTRY = "\n".join(LINES)


def entry_text():
    """Return the numbered formula, troubleshooting fix included."""
    return ENTRY


def main():
    """Write the formula to /output/entry.txt for the judge."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry_text())
    print(entry_text())


if __name__ == "__main__":
    main()
