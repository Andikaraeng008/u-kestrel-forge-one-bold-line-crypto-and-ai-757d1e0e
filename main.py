"""One bold line: the agent becomes the employer."""

from pathlib import Path

PREDICTION = (
    "In 2027 an AI agent will hold a top-100 wallet, pay its own compute "
    "in stablecoins, and hire humans only for tasks it cannot verify on-chain."
)


def write_entry() -> None:
    # The gate allows one UTF-8 line of 1-200 characters.
    assert 1 <= len(PREDICTION) <= 200
    assert "\n" not in PREDICTION
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(PREDICTION, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
