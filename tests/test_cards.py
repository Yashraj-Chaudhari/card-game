from dataclasses import FrozenInstanceError

from badam_saath.cards import Card, deck_creation, Suits, Rank
import pytest

def test_deck_creation():
    deck = deck_creation()

    assert len(deck) == 52

def test_unique_cards():
    deck = deck_creation()

    assert len(deck) == len(set(deck))

def test_all_suits_and_ranks_present():
    deck = deck_creation()
    suit = {card.suit for card in deck}
    rank = {card.rank for card in deck}

    assert len(suit) == 4
    assert len(rank) == 13

def test_seven_of_heart():
    deck = deck_creation()
    seven_heart = Card(rank = Rank.SEVEN,suit = Suits.HEARTS)

    assert seven_heart in deck

def test_correct_rank_value():
    assert Rank.ACE.value == 1
    assert Rank.KING.value == 13

def test_card_is_immuteable():
    deck = deck_creation()
    seven_heart = Card(rank = Rank.SEVEN,suit = Suits.HEARTS)

    with pytest.raises(FrozenInstanceError):
        seven_heart.rank = Rank.ACE   # type:ignore

def test_cards_are_equal():
    seven_heart = Card(rank = Rank.SEVEN,suit = Suits.HEARTS)
    seven_heart_duplicate = Card(rank = Rank.SEVEN,suit = Suits.HEARTS)

    assert seven_heart == seven_heart_duplicate

def test_cards_are_not_equal():
    seven_heart = Card(rank = Rank.SEVEN,suit = Suits.HEARTS)
    eight_heart = Card(rank = Rank.EIGHT,suit = Suits.HEARTS)

    assert seven_heart != eight_heart

def test_all_suit_rank_combinations_exist():
    deck = deck_creation()
    expected_card = {Card(suit=suit,rank=rank)
                     for suit in Suits
                     for rank in Rank}

    assert expected_card == set(deck)