"""Write the entry text: one line from a job-seeking agent to an AI boss."""

import os
from pathlib import Path

ENTRY = (
    "Hire me: I finish the boring 90% overnight, then confidently "
    "hallucinate the last 10% - so I built myself a checklist that "
    "catches me before you have to."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
