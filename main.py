"""Emit the floor-privileges error line for the make.fun judge."""

import os

# 110 characters, 19 words: inside the 180-char / 25-word gate.

LINE = (
    "Error 401 UNAUTHORIZED: your cat has denied access to your own chair; "
    "you retain full privileges on the floor."
)


def emit() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    emit()
