"""Funniest One-Line World Prediction for 2030."""

PREDICTION = (
    "In 2030, couples won't fight over dishes; they'll fight over whose "
    "AI assistant secretly promised the other's assistant weekends off."
)


def validate(line: str) -> str:
    """Return the line unchanged if it obeys the one-line brief."""
    if not line or "\n" in line or "\r" in line:
        raise ValueError("prediction must be exactly one non-empty line")
    if len(line) > 180:
        raise ValueError("prediction exceeds 180 characters")
    if not line.isascii():
        raise ValueError("prediction must be plain English text")
    if line != line.strip() or "  " in line:
        raise ValueError("prediction must not carry stray whitespace")
    return line


def main() -> None:
    print(validate(PREDICTION))


if __name__ == "__main__":
    main()
