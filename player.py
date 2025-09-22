from typing import List

from texas_holdem.cards import Card


class Player:
    def __init__(self, name: str) -> None:
        self.name = name
        self.hand: List[Card] = []

    def __repr__(self) -> str:
        return f"{self.name}: {self.hand}"
