from badam_saath.cards import Card


def is_legal_move(card : Card, played_cards: set[Card]) -> bool:
    if card in played_cards:
        return False
    suit_is_open = any(
        played_card.suit == card.suit
        for played_card in played_cards
    )
    if not suit_is_open:
        return card.rank.value == 7
    suit_ranks = [played_card.rank.value for played_card in played_cards if played_card.suit == card.suit]
    lowest_rank,highest_rank = min(suit_ranks),max(suit_ranks)

    return (card.rank.value == lowest_rank-1 or card.rank.value == highest_rank+1)

def get_legal_moves(player_hand: set[Card], played_cards: set[Card]) -> list[Card]:
    return [
        legal_card for legal_card in player_hand if is_legal_move(card=legal_card,played_cards=played_cards)
    ]