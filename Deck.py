from utils import make_deck  # type: ignore
from math import ceil
class Deck:
    def __init__(self, ndeck=1, deck_estimation = 2):
        self.ndeck = ndeck
        self.cards = make_deck(ndeck)
        self.count = 0
        self.deck_estimation = deck_estimation

    def decks_remaining(self):
        return ceil((len(self.cards) / 52) * self.deck_estimation) / self.deck_estimation

    def draw(self):
        card = self.cards.pop()
        if card in (2,3,4,5,6):
            self.count += 1
        elif card in (10,'A','J','Q','K'):
            self.count -= 1
        return card
    
    def shuffle(self):
        self.cards = make_deck(self.ndeck)
        self.count = 0
        
    
        
