import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late, my cat sat on my clean shirt, I changed, and she "
    "sat on the spare too, so this is the shirt she rejected yesterday."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
