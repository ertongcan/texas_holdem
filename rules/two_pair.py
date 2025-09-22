from typing import List

from texas_holdem.cards import RANK_VALUE, VALUE_TO_RANK, Card
from texas_holdem.handrank import HandRank
from texas_holdem.rules.base_rule import HandRule


class TwoPair(HandRule):
    def match(self, cards: List[Card]) -> HandRank | None:
        counts = {}
        for c in cards:
            counts[RANK_VALUE[c.rank]] = counts.get(RANK_VALUE[c.rank], 0) + 1
        pairs = sorted([v for v, cnt in counts.items() if cnt >= 2], reverse=True)
        if len(pairs) >= 2:
            return HandRank(
                2, f"Two Pair: {VALUE_TO_RANK[pairs[0]]}s and {VALUE_TO_RANK[pairs[1]]} - {[pairs[0], pairs[1]]}"
            )
        return None
