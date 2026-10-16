import pytest

from badam_saath.cards import Card, Rank, Suits
from badam_saath.rules import get_legal_moves, is_legal_move


def c(rank: Rank, suit: Suits = Suits.HEARTS) -> Card:
    return Card(rank=rank, suit=suit)


def test_unopened_suit_can_only_be_opened_with_seven():
    played = [c(Rank.SEVEN, Suits.CLUBS)]
    assert is_legal_move(c(Rank.SEVEN), played)
    assert not is_legal_move(c(Rank.SIX), played)
    assert not is_legal_move(c(Rank.EIGHT), played)


def test_only_adjacent_endpoint_cards_are_legal():
    played = [c(Rank.SEVEN), c(Rank.EIGHT), c(Rank.SIX)]
    assert is_legal_move(c(Rank.FIVE), played)
    assert is_legal_move(c(Rank.NINE), played)
    assert not is_legal_move(c(Rank.TEN), played)
    assert not is_legal_move(c(Rank.SEVEN), played)


def test_ace_is_low_and_king_is_high_without_wraparound():
    low_board = [c(Rank.SEVEN), c(Rank.SIX), c(Rank.FIVE), c(Rank.FOUR),
                 c(Rank.THREE), c(Rank.TWO), c(Rank.ACE)]
    assert not is_legal_move(c(Rank.KING), low_board)
    assert not is_legal_move(c(Rank.TWO), low_board)

    high_board = [c(Rank.SEVEN), c(Rank.EIGHT), c(Rank.NINE), c(Rank.TEN),
                  c(Rank.JACK), c(Rank.QUEEN), c(Rank.KING)]
    assert not is_legal_move(c(Rank.ACE), high_board)
    assert not is_legal_move(c(Rank.QUEEN), high_board)


def test_get_legal_moves_filters_hand_and_sorts_stably():
    played = [c(Rank.SEVEN, Suits.HEARTS), c(Rank.SEVEN, Suits.CLUBS)]
    hand = [
        c(Rank.EIGHT, Suits.HEARTS),
        c(Rank.SIX, Suits.HEARTS),
        c(Rank.SEVEN, Suits.DIAMONDS),
        c(Rank.SEVEN, Suits.CLUBS),
        c(Rank.NINE, Suits.HEARTS),
        c(Rank.SEVEN, Suits.SPADES),
    ]

    assert get_legal_moves(hand, played) == [
        c(Rank.SIX, Suits.HEARTS),
        c(Rank.EIGHT, Suits.HEARTS),
        c(Rank.SEVEN, Suits.SPADES),
        c(Rank.SEVEN, Suits.DIAMONDS),
    ]


def test_empty_hand_and_empty_tableau():
    assert get_legal_moves([], []) == []
    assert get_legal_moves([c(Rank.SEVEN)], []) == [c(Rank.SEVEN)]


@pytest.mark.parametrize("rank", list(Rank))
def test_unopened_suit_rejects_every_non_seven(rank):
    if rank == Rank.SEVEN:
        return
    assert not is_legal_move(c(rank), [])
