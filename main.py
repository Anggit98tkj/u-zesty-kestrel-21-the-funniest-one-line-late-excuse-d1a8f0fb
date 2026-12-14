import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late, I got stuck behind a goose that had "
    "right of way and absolutely knew it."
)


def main():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
