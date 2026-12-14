import os

# Sharpened draft: concrete details added.
ENTRY = "1) ANCHOR reference sheet CHAR-v1. 2) PROMPT with anchors, action, camera, light, negative prompt. 3) Same seed/reference/LoRA, locked wardrobe and props. 4) One voice profile, dialogue first, lip-sync, ducked music. 5) Deflicker, upscale, export."


def main():
    """Write the entry where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
