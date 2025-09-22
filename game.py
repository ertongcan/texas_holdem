from typing import List

from texas_holdem.cards import Card, Deck
from texas_holdem.hand_evaluator import HandEvaluator
from texas_holdem.player import Player


class TexasHoldem:
    """
    A simplified Texas Hold'em game flow.

    - Deals hole cards, flop, turn, and river.
    - Evaluates all players' best 5-card hands at showdown.
    - Declares the winner based on hand strength.
    """

    def __init__(self, players: List[Player]) -> None:
        self.players = players
        self.deck = Deck()
        self.community: List[Card] = []

    def deal_hole_cards(self) -> None:
        for p in self.players:
            p.hand = self.deck.deal(2)

    def deal_flop(self) -> None:
        self.community.extend(self.deck.deal(3))

    def deal_turn(self) -> None:
        self.community.append(self.deck.deal(1)[0])

    def deal_river(self) -> None:
        self.community.append(self.deck.deal(1)[0])

    def showdown(self) -> None:
        scores = []
        for p in self.players:
            rank = HandEvaluator.evaluate(p.hand + self.community)
            scores.append((rank, p))
        winner = max(scores, key=lambda x: x[0])
        for rank, p in scores:
            print(f"{p.name}: {p.hand} | {rank}")
        print("Community:", self.community)
        print(f"Winner: {winner[1].name} with {winner[0].name}")
