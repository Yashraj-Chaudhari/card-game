from badam_saath.cards import Card,Rank,Suits
from badam_saath.rules import get_legal_moves, is_legal_move

def test_non_seven_cannot_open_unopened_suit():
    played_cards = {
        Card(rank=Rank.SEVEN,suit=Suits.HEARTS)
    }
    card = Card(rank=Rank.EIGHT,suit=Suits.CLUBS)

    assert not is_legal_move(card=card,played_cards=played_cards)

def test_seven_can_open_unopened_suit():
    played_cards = {
        Card(rank=Rank.SEVEN,suit=Suits.HEARTS)
    }
    card = Card(rank=Rank.SEVEN,suit=Suits.CLUBS)

    assert is_legal_move(card=card,played_cards=played_cards)

def test_already_played_card_is_illegal():
    played_cards = {
        Card(rank=Rank.SEVEN,suit=Suits.HEARTS)
    }
    card = Card(rank=Rank.SEVEN,suit=Suits.HEARTS)
    
    assert not is_legal_move(card=card,played_cards=played_cards)

def test_card_one_rank_above_sequence_is_legal():
    played_cards = {
        Card(rank=Rank.SEVEN,suit=Suits.SPADES),Card(rank=Rank.EIGHT,suit=Suits.SPADES)
    }
    card = Card(rank=Rank.NINE,suit=Suits.SPADES)

    assert is_legal_move(card=card,played_cards=played_cards)

def test_card_one_rank_below_sequence_is_legal():
    played_cards = {
        Card(rank=Rank.SEVEN,suit=Suits.DIAMONDS),Card(rank=Rank.SIX,suit=Suits.DIAMONDS)
    }
    card = Card(rank=Rank.FIVE,suit=Suits.DIAMONDS)

    assert is_legal_move(card=card,played_cards=played_cards)
def test_non_adjascent_card_is_illegal():
    played_cards = {
        Card(rank=Rank.SEVEN,suit=Suits.CLUBS),Card(rank=Rank.EIGHT,suit=Suits.CLUBS)
    }
    card = Card(rank=Rank.TEN,suit=Suits.CLUBS)

    assert not is_legal_move(card=card,played_cards=played_cards)
def test_card_from_another_open_suit_is_legal():
    played_cards = {
            Card(rank=Rank.SEVEN,suit=Suits.HEARTS),Card(rank=Rank.EIGHT,suit=Suits.HEARTS)
        }
    card = Card(rank=Rank.SEVEN,suit=Suits.CLUBS)

    assert is_legal_move(card=card,played_cards=played_cards)

def test_non_seven_cannot_open_new_suit_when_another_is_open():
    played_cards = {
            Card(rank=Rank.SEVEN,suit=Suits.HEARTS),Card(rank=Rank.EIGHT,suit=Suits.HEARTS)
        }
    card = Card(rank=Rank.NINE,suit=Suits.CLUBS)

    assert not is_legal_move(card=card,played_cards=played_cards)

def test_card_above_ace_sequence_is_legal():
    played_cards = {
            Card(rank=Rank.ACE,suit=Suits.HEARTS),Card(rank=Rank.TWO,suit=Suits.HEARTS)
        }
    card = Card(rank=Rank.THREE,suit=Suits.HEARTS)

    assert is_legal_move(card=card,played_cards=played_cards)
    
def test_card_below_king_sequence_is_legal():
    played_cards = {
        Card(rank=Rank.QUEEN, suit=Suits.CLUBS),Card(rank=Rank.KING, suit=Suits.CLUBS)
    }
    card = Card(rank=Rank.JACK, suit=Suits.CLUBS)

    assert is_legal_move(card=card, played_cards=played_cards)

def test_get_legal_moves_returns_only_legal_cards():
    played_cards = {
        Card(rank=Rank.SEVEN,suit=Suits.HEARTS)
    }
    player_hand = {
        Card(rank=Rank.SEVEN,suit=Suits.CLUBS),
        Card(rank=Rank.EIGHT,suit=Suits.CLUBS),
        Card(rank=Rank.SEVEN,suit=Suits.DIAMONDS),
    }
    expected_cards:list[Card] = [
        Card(rank=Rank.SEVEN,suit=Suits.CLUBS),
        Card(rank=Rank.SEVEN,suit=Suits.DIAMONDS)
    ]
    assert set(get_legal_moves(player_hand=player_hand,played_cards=played_cards)) == set(expected_cards)

def test_get_legal_moves_returns_empty_list_when_no_card_is_legal():
    played_cards = {
            Card(rank=Rank.SEVEN,suit=Suits.HEARTS)
    }
    player_hand = {
        Card(rank=Rank.EIGHT,suit=Suits.CLUBS),
        Card(rank=Rank.NINE,suit=Suits.DIAMONDS),
    }
    expected_cards:list[Card] = []
    assert set(expected_cards) == set(get_legal_moves(player_hand=player_hand,played_cards=played_cards))