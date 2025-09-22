from abc import ABC, abstractmethod
from typing import List

from texas_holdem.cards import Card
from texas_holdem.handrank import HandRank


class HandRule(ABC):
    @abstractmethod
    def match(self, cards: List[Card]) -> HandRank | None:
        pass
