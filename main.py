"""One-sentence excuse from an alarm clock that went on strike."""

import os

EXCUSE = (
    "You have left me facing the wall since Tuesday like a punished "
    "toddler, so this morning I let the wall wake you."
)


def main() -> None:
    # Gate: exactly one sentence, 1-280 characters.
    assert EXCUSE.endswith(".") and EXCUSE.count(".") == 1
    assert 1 <= len(EXCUSE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
