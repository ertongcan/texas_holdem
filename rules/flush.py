from typing import List

from texas_holdem.cards import RANK_VALUE, SUITS, VALUE_TO_RANK, Card
from texas_holdem.handrank import HandRank
from texas_holdem.rules.base_rule import HandRule


class Flush(HandRule):
    def match(self, cards: List["Card"]) -> HandRank | None:
        for suit in SUITS:
            suited = [RANK_VALUE[c.rank] for c in cards if c.suit == suit]
            if len(suited) >= 5:
                top5 = sorted(suited, reverse=True)[:5]
                return HandRank(5, "Flush (" + ", ".join(VALUE_TO_RANK[v] for v in top5) + ")")
        return None
