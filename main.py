import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late, my elevator stopped at every floor for small talk "
    "with neighbours I have successfully avoided for three years."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
