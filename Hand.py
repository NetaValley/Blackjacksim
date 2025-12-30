from utils import hand_value, card_value # type: ignore
class Hand:
    def __init__(self,cards=None):
        self.cards = cards or []
        self.double = False
        self.stand = False

    def value(self):
        return hand_value(self.cards)
    
    def hit(self,card):
        self.cards.append(card)

    def is_split(self):
        return (len(self.cards) == 2 and card_value(self.cards[0]) == card_value(self.cards[1]))
    
    def is_soft(self):
        return (len(self.cards) == 2 and 'A' in self.cards)
    
    def is_blackjack(self):
        return (len(self.cards) == 2 and "A" in self.cards and (10 in self.cards or "Q" in self.cards or "J" in self.cards or "K" in self.cards))
    
    def is_bust(self):
        return (hand_value(self.cards) > 21)
    
    def is_H17(self):
        return self.value() == 17 and any(card == 'A' for card in self.cards)

    
    
    
    
