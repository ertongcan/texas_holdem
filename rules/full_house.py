from typing import List

from texas_holdem.cards import RANK_VALUE, VALUE_TO_RANK, Card
from texas_holdem.handrank import HandRank
from texas_holdem.rules.base_rule import HandRule


class FullHouse(HandRule):
    def match(self, cards: List[Card]) -> HandRank | None:
        counts = {}
        for c in cards:
            counts[RANK_VALUE[c.rank]] = counts.get(RANK_VALUE[c.rank], 0) + 1
        threes = [v for v, cnt in counts.items() if cnt >= 3]
        pairs = [v for v, cnt in counts.items() if cnt >= 2 and v not in threes]
        if threes and (pairs or len(threes) > 1):
            three = max(threes)
            pair = max(pairs) if pairs else sorted(threes)[-2]
            return HandRank(6, f"Full House: {VALUE_TO_RANK[three]}s full of {VALUE_TO_RANK[pair]}s - {[three, pair]}")
        return None
