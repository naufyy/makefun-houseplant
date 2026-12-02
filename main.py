"""Drama Queen Houseplant entry: write the winning one-line complaint to /output/entry.txt."""
import os

TEXT = "The cactus next door got a drink on Tuesday. I have been here since March, and I am starting to take it personally."


def main():
    if not (1 <= len(TEXT) <= 140):
        raise ValueError("entry must be 1-140 characters, got %d" % len(TEXT))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
