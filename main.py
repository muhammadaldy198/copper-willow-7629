"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself I look rested, then at 7:21 the bathroom mirror shows "
    "a man who has been negotiated with by his own pillow and lost."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
