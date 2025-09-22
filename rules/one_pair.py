from typing import List

from texas_holdem.cards import RANK_VALUE, VALUE_TO_RANK, Card
from texas_holdem.handrank import HandRank
from texas_holdem.rules.base_rule import HandRule


class OnePair(HandRule):
    def match(self, cards: List[Card]) -> HandRank | None:
        counts = {}
        for c in cards:
            counts[RANK_VALUE[c.rank]] = counts.get(RANK_VALUE[c.rank], 0) + 1
        pairs = [v for v, cnt in counts.items() if cnt == 2]
        if pairs:
            pair = max(pairs)
            return HandRank(1, f"One Pair of {VALUE_TO_RANK[pair]} - {[pair]}")
        return None
