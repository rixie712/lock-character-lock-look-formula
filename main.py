import os

# One reusable AI video formula that locks character, voice, sound and finish across every shot.
ENTRY = "LOCK THE LOOK - reuse verbatim every shot:\n1) ANCHOR: one reference sheet (front/side/3-4, expressions, palette hexes, proportions, hair, outfit, signature prop); name it CHAR-v1, never redesign mid-story.\n2) PROMPT: \"CHAR-v1 [exact anchors], [action/emotion], [shot size + camera move], [location/light], [style], negative: different face/hair/outfit, extra fingers, morphing, flicker.\"\n3) CONTINUITY: same seed + reference image every clip; LoRA/adapter if supported; lock wardrobe, props, background plate; cut on action, match eyeline/screen direction.\n4) VOICE: one cloned/preset voice profile, fixed pitch/pace; record dialogue first, animate to it; lip-sync, then room tone, ambience, music ducked -12dB under speech, SFX on action.\n5) FINISH: deflicker, fix hands/face per frame, upscale, interpolate to 24fps, export 1080x1920 H.264.\nFIX: drift=raise reference weight; flicker=lower motion; bad lips=shorten lines."


def main():
    """Write the entry where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
