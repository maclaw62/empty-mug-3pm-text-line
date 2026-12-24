"""An empty mug texts its owner at 3 PM."""

import os

LINE = (
    "It's 3 PM, I'm empty, and the water cooler is telling everyone. "
    "Refill me before I start texting your boss."
)


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # refill or else


if __name__ == "__main__":
    main()
