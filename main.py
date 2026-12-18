"""The Cold-Email Subject Line Formula entry.

Writes the selected formula to
$MAKEFUN_OUTPUT_DIR/entry.txt. It was picked from drafted
candidates and revised once to include a worked example.
"""

import os
from pathlib import Path

ENTRY = """Formula: [First name], [their visible win] - [one small upgrade]?
Example: Maya, your 12k waitlist - one email to wake it?
Fill rule: name + proof you looked + one concrete gain, under 9 words."""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt does not match the selected formula"
    assert 1 <= len(written) <= 280, "entry length outside the gate"
    print(f"wrote {target} ({len(written)} chars, verified)")


if __name__ == "__main__":
    main()
