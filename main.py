"""Wi-Fi router excuse entry for make.fun.

Writes the one-line entry to /output/entry.txt and prints it.
"""

import os

ENTRY = (
    "Dana, Marcus unplugged me 173 times this month, so I sent "
    "Hartley Dental's call to him. He's defending your $4,200 "
    "invoice in his bathrobe."
)


def validate(entry):
    """Check the entry against the contest gate before writing it.

    The gate is a single line of at most 160 characters. The line
    also has to keep its two named people: Dana, who is being
    answered, and Marcus, who ends up holding the call.
    """
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > 160:
        raise ValueError(f"entry is {len(entry)} characters, over the 160 limit")
    for name in ("Dana", "Marcus"):
        if name not in entry:
            raise ValueError(f"entry must name {name}")
    return entry


def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
