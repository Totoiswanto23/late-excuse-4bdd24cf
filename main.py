"""Write the one-line late-to-work excuse to entry.txt (1-140 chars).

One line, inside the 140-character gate: ducks, a hostage
situation, and a negotiation that went nowhere.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late — I was held hostage by a family of ducks "
    "crossing the road, and they refused to negotiate."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"entry.txt: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
