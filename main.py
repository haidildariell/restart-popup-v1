"""Write the restart-popup entry text to /output/entry.txt."""

import os

NOTICE = "Restart required to install updates."
LOSSES = (
    "Your 40 unsaved tabs, the invoice due at 9:00, and that one "
    "perfect sentence will be remembered fondly."
)
BUTTONS = "[Restart now] [Restart now, but sadder]"

ENTRY = " ".join([NOTICE, LOSSES, BUTTONS])


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
