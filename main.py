"""Entry point: emit the one-sentence umbrella excuse."""

from pathlib import Path

SENTENCE = (
    "My umbrella did not break; it filed for divorce mid-storm "
    "and left me the rain as a parting gift."
)


def main() -> None:
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(SENTENCE + "\n", encoding="utf-8")
    except OSError:
        pass  # local run without /output: the printed line is the entry
    print(SENTENCE)


if __name__ == "__main__":
    main()
