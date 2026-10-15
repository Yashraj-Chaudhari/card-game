from enum import Enum
from dataclasses import dataclass

class Suits (Enum): 
    """Enumeration for the four suits in a standard deck of cards."""
    HEARTS  = "hearts"
    CLUBS = "clubs"
    SPADES = "spades"
    DIAMONDS = "diamonds"

class Rank(Enum):
    """Enumeration for the ranks in a standard deck of cards."""
    ACE = 1
    TWO = 2
    THREE = 3
    FOUR = 4
    FIVE = 5
    SIX = 6
    SEVEN =7
    EIGHT = 8
    NINE = 9
    TEN = 10
    JACK = 11
    QUEEN = 12
    KING = 13

@dataclass(frozen=True)
class Card:
    """Class representing a playing card with a suit and rank.
    Attributes:
        suit (Suits): The suit of the card.
        rank (Rank): The rank of the card.
    """
    rank : Rank
    suit : Suits

def deck_creation() -> list[Card]:
    """Creates a standard deck of 52 playing cards.
    Returns:
        list[Card]: A list of all 52 playing cards.
    """
    deck : list[Card] = []
    for suit in Suits:
        for rank in Rank:
            deck.append(Card(rank=rank, suit=suit))
    return deck
