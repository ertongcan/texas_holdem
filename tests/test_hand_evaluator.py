from texas_holdem.cards import Card
from texas_holdem.hand_evaluator import HandEvaluator


def get_rank_suit(s: str) -> Card:
    """
    Helper to create Card from a short string like 'AS', 'TD', '9H'.
    Assumes ranks use 'T' for ten.
    """

    rank = s[:-1]
    suit = s[-1]
    return Card(rank, suit)


def test_full_house():
    cards = [get_rank_suit(x) for x in ("KH", "KS", "KD", "9C", "9D")]
    hr = HandEvaluator.evaluate(cards)
    assert hr.category == 6


def test_flush():
    cards = [get_rank_suit(x) for x in ("2H", "5H", "8H", "JH", "KH")]
    hr = HandEvaluator.evaluate(cards)
    assert hr.category == 5


def test_straight_wheel():
    cards = [get_rank_suit(x) for x in ("AS", "2H", "3D", "4C", "5S")]
    hr = HandEvaluator.evaluate(cards)
    assert hr.category == 4


def test_two_pair():
    cards = [get_rank_suit(x) for x in ("5H", "5C", "8D", "8S", "KH")]
    hr = HandEvaluator.evaluate(cards)
    assert hr.category == 2


def test_one_pair():
    cards = [get_rank_suit(x) for x in ("9H", "9C", "AS", "QD", "JC")]
    hr = HandEvaluator.evaluate(cards)
    assert hr.category == 1


def test_high_card():
    cards = [get_rank_suit(x) for x in ("AS", "KD", "9C", "6H", "3D")]
    hr = HandEvaluator.evaluate(cards)
    assert hr.category == 0
