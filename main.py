"""Funniest One-Line World Prediction for 2030."""

PREDICTION = (
    "In 2030, couples will argue less about chores and more about "
    "whose AI assistant promised the other one's assistant a weekend off."
)


def main() -> None:
    assert len(PREDICTION) <= 180
    assert "\n" not in PREDICTION
    print(PREDICTION)


if __name__ == "__main__":
    main()
