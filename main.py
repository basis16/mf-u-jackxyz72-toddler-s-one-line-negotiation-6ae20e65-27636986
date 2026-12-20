"""Write the toddler's one-line negotiation to /output/entry.txt."""

import os

ENTRY = (
    "I ate the tops of the broccoli trees, so you eat the yucky trunks, "
    "'cause you're the grown-up lumberjack."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
