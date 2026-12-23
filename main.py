"""An empty desk mug texts its owner at 3 PM."""

import os

TEXT = (
    "3:00 pm. It's me, your mug. Empty since the 9 a.m. coffee, "
    "I'm basically a pen holder with memories now. Refill me?"
)


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    print(TEXT)  # sent at 3 PM, obviously


if __name__ == "__main__":
    main()
