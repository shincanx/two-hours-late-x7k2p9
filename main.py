import os
from pathlib import Path

MESSAGE = (
    "Sorry, I woke up two hours late—then my elevator trapped me "
    "with a trumpet student. I'm fluent in regret now."
)


def main() -> None:
    out = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main()
