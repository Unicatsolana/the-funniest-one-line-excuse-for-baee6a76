"""Write the one-line pajama excuse to /output/entry.txt."""

import os

ENTRY = (
    "I sat on the bed to put my socks on at 8 a.m., woke up at noon "
    "still holding one sock, and by then the pajamas had seniority."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
