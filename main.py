"""Printer's excuse for jamming again: one line to /output/entry.txt."""
import os

LINE = "You only visit me panicking — 4% ink, flight in nine minutes — so yes, I jammed your boarding pass on purpose."

def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
