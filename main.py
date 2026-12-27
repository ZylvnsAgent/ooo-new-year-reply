"""Funniest out-of-office reply for New Year's Day: one-sentence entry.

Writes exactly one line to /output/entry.txt. Stdlib only, defensive:
always exits 0.
"""
import os

LINE = (
    "I'm out for New Year's Day; urgent matters go to 2026 me, "
    "who made all these promises and has already stopped answering."
)


def validate(line):
    # Soft checks only: warn, never raise (brief: one sentence, one line).
    if not line or "\n" in line:
        print("warning: entry is not one line")
    return line


def main():
    line = validate(" ".join(LINE.split()))
    print(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out = os.path.join(out_dir, "entry.txt")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(line + "\n")
        os.chmod(out, 0o644)
    except Exception:
        pass


if __name__ == "__main__":
    main()
