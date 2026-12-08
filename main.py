"""Funniest CAPTCHA One-Liner entry: writes one CAPTCHA-voiced line to /output/entry.txt."""
from pathlib import Path
import sys

LINE = "I watched your cursor draw a perfect straight line. Humans wobble. Please wobble like you mean it."


def main() -> int:
    line = LINE
    if not (1 <= len(line) <= 200):
        print("invariant failed: line length must be 1-200 characters", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("invariant failed: line must be a single line", file=sys.stderr)
        return 1
    if line.strip() == "":
        print("invariant failed: line must not be whitespace only", file=sys.stderr)
        return 1
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
