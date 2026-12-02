from pathlib import Path

LINE = (
    "The missing sock isn't missing. It's behind the drum, "
    "it's been there six months, and it asked me to tell you "
    "it died in the wash. I'm in on it now."
)


def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
