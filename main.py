"""Write the one-line pajamas excuse to /output/entry.txt."""

import os

ENTRY = (
    "The delivery guy has seen me in these pajamas three days straight, "
    "so changing now would make it a whole thing."
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
