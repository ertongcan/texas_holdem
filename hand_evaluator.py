from typing import List

from texas_holdem.cards import Card
from texas_holdem.handrank import HandRank
from texas_holdem.rules.flush import Flush
from texas_holdem.rules.four_of_a_kind import FourOfAKindRule
from texas_holdem.rules.full_house import FullHouse
from texas_holdem.rules.one_pair import OnePair
from texas_holdem.rules.straight import Straight
from texas_holdem.rules.two_pair import TwoPair


class HandEvaluator:
    """
    Evaluates a poker hand by checking rules in descending order of strength.

    Rules are modularized (e.g., Four of a Kind, Full House, Flush).
    Falls back to High Card if no other category matches.
    """

    RULES: List = [
        FourOfAKindRule(),
        FullHouse(),
        Flush(),
        Straight(),
        TwoPair(),
        OnePair(),
    ]

    @staticmethod
    def evaluate(cards: List[Card]) -> HandRank:
        for rule in HandEvaluator.RULES:
            rank = rule.match(cards)
            if rank:
                return rank

        # fallback to high card
        from texas_holdem.cards import RANK_VALUE, VALUE_TO_RANK

        values = sorted([RANK_VALUE[c.rank] for c in cards], reverse=True)[:5]
        return HandRank(0, "High Card " + ", ".join(VALUE_TO_RANK[v] for v in values))
