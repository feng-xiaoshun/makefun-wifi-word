# One-word Wi-Fi speed entry for make.fun.
# Writes one word, then a punchy note of at most 8 words,
# inside 180 characters, to /output/entry.txt.
# "Glacial" is the one word; the note is 4 words, 27 chars,
# and the whole entry is 35 chars, inside the 1-180 gate.
import os

TEXT = "Glacial\nStill loading. Please hold."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
