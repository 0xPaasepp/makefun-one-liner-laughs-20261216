import os

# One sentence, light humour, comfortably inside the 1-200 character gate.
LINE = "Three years ago I bought 'How to Stop Procrastinating'; it's still shrink-wrapped, which honestly feels like a five-star review."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
