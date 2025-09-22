from typing import List

from texas_holdem.cards import RANK_VALUE, VALUE_TO_RANK, Card
from texas_holdem.handrank import HandRank
from texas_holdem.rules.base_rule import HandRule


class FourOfAKindRule(HandRule):
    def match(self, cards: List[Card]) -> HandRank | None:
        counts = {}
        for c in cards:
            counts[RANK_VALUE[c.rank]] = counts.get(RANK_VALUE[c.rank], 0) + 1
        quads = [v for v, cnt in counts.items() if cnt == 4]
        if quads:
            return HandRank(7, f"Four of a Kind: {VALUE_TO_RANK[max(quads)]}s - {[max(quads)]}")
        return None
