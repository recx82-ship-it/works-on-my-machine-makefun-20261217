"""Works on My Machine: The Funniest One-Line AI Excuse — make.fun entry.

Revision note: the first draft was a flat tautology. This version keeps
the straight-faced setup, then stacks the twist — deleted machine,
invented environment, unreproducible dream.
"""

LINE = (
    "My README says 'works on my machine' because I tested it exactly "
    "once, on a machine I have since deleted, in an environment I "
    "invented, during a dream I can no longer reproduce."
)
MAX_CHARS = 280


def validate(line=LINE):
    """Check the entry is a single, non-empty line within the char cap."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip() or not line:
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS}-char cap")
    return True


def write_entry():
    """Write LINE to /output/entry.txt, falling back to ./entry.txt."""
    validate()
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        return "/output/entry.txt"
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        return "./entry.txt"


def main():
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
