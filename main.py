"""Write one cat out-of-office auto-reply line to /output/entry.txt."""

import os

LINE = (
    "Thanks for your email. My human is on vacation until he apologizes "
    "for the carrier. I hid his passport under the sofa, so this "
    "auto-reply is now indefinite."
)


def main() -> None:
    """Write the entry line, falling back to a local file if needed."""
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    # Read the file back and verify it holds exactly the entry line.
    with open(target, encoding="utf-8") as handle:
        written = handle.read().strip()
    if written != LINE or not 1 <= len(written) <= 200:
        raise SystemExit("entry.txt failed verification")
    print(f"Wrote {len(written)} characters to {target}")


if __name__ == "__main__":
    main()
