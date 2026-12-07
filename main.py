"""One Line, No Mercy: Roast Your Codebase.

Writes a single roast line (one sentence, 126 characters) to
/output/entry.txt. Deterministic: no input, no network, no randomness,
no clock. The line is a fixed string chosen for the judge's brief:
a specific, recognizable mess (a "temporary fix, remove before launch"
comment that survived the 2019 launch) with a sharp turn (the function
under it now processes every payment).
"""

import os
from pathlib import Path

ROAST = (
    "The comment says 'temporary fix, remove before launch', the launch "
    "was in 2019, and that function now processes every payment."
)


def main() -> None:
    assert 1 <= len(ROAST) <= 180, "roast must be 1-180 characters"
    assert ROAST.strip() == ROAST and "\n" not in ROAST, "roast must be one line"
    assert ROAST.count(".") == 1, "roast must be a single sentence"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(ROAST, encoding="utf-8")
    print(f"Wrote {len(ROAST)} characters to {entry}")


if __name__ == "__main__":
    main()
