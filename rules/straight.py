from typing import List

from texas_holdem.cards import RANK_VALUE, VALUE_TO_RANK, Card
from texas_holdem.handrank import HandRank
from texas_holdem.rules.base_rule import HandRule


class Straight(HandRule):
    def match(self, cards: List[Card]) -> HandRank | None:
        values = sorted({RANK_VALUE[c.rank] for c in cards})
        for i in range(len(values) - 4):
            if values[i + 4] - values[i] == 4:
                return HandRank(4, f"Straight to {VALUE_TO_RANK[values[i + 4]]} - {[values[i + 4]]}")
        # Special case: A-2-3-4-5
        if set([14, 2, 3, 4, 5]).issubset(values):
            return HandRank(4, f"Straight to 5 - {[5]}")
        return None
