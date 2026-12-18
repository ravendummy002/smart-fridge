import os
from pathlib import Path


MESSAGE = (
    "Family motion alert: fourth fridge-door opening at 2 AM, and the "
    "leftover rice is requesting witness protection from the returning spoon."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    os.makedirs(output_dir, exist_ok=True)
    (output_dir / "entry.txt").write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main()
