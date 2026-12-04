import os

SENTENCE = (
    "Next week an AI agent will panic-sell Bitcoin at $97,000, buy it back "
    "at $103,000, and file the loss under conviction — while Bitcoin does "
    "what it always does: ruins somebody's weekend."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
