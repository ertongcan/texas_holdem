class HandRank:
    """
    Represents the result of a hand evaluation.
    """

    def __init__(self, category: int, name: str) -> None:
        self.category = category
        self.name = name

    def __lt__(self, other: "HandRank") -> bool:
        return (self.category) < (other.category)

    def __repr__(self) -> str:
        return f"{self.name}"
