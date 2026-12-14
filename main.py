import os

# First draft of the entry.
ENTRY = "1) Reference sheet with face, hair, outfit, palette. 2) Prompt template with action, camera, light, negative prompt. 3) Same seed and reference image every clip."


def main():
    """Write the entry where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
