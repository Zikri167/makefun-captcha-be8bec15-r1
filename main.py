"""Funniest CAPTCHA One-Liner entry: writes one CAPTCHA-voiced line to /output/entry.txt."""
from pathlib import Path
import sys

LINE = "I watched your cursor draw a perfect straight line. Humans wobble. Please wobble like you mean it."


def validate(line: str) -> str | None:
    """Return an invariant failure message, or None when the line is valid."""
    if not (1 <= len(line) <= 200):
        return "line length must be 1-200 characters"
    if "\n" in line or "\r" in line:
        return "line must be a single line"
    if line.strip() == "":
        return "line must not be whitespace only"
    return None


def main() -> int:
    line = LINE
    problem = validate(line)
    if problem is not None:
        print(f"invariant failed: {problem}", file=sys.stderr)
        return 1
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
