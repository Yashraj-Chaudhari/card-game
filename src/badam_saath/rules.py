"""Legal-move helpers for Badam Saath (Sevens)."""

from badam_saath.cards import Card, Rank, Suits


def is_legal_move(card: Card, played_cards: list[Card]) -> bool:
    """Return whether *card* extends the current tableau legally.

    A suit that has not been opened can only be opened with its seven.
    Once opened, a card must extend the lowest or highest played rank in
    that suit by exactly one. Ace is low and King is high; there is no wrap.
    This function checks tableau legality only, not whose turn it is or
    whether the card belongs to that player's hand.
    """
    if card in played_cards:
        return False

    suit_cards = [played for played in played_cards if played.suit == card.suit]
    if not suit_cards:
        return card.rank == Rank.SEVEN

    ranks = [played.rank.value for played in suit_cards]
    return card.rank.value in (min(ranks) - 1, max(ranks) + 1)


def get_legal_moves(hand: list[Card], played_cards: list[Card]) -> list[Card]:
    """Return all legal cards in *hand*, in stable suit-then-rank order."""
    legal = [card for card in hand if is_legal_move(card, played_cards)]
    suit_order = {suit: index for index, suit in enumerate(Suits)}
    return sorted(legal, key=lambda card: (suit_order[card.suit], card.rank.value))
