from utils import card_value
from Strategy import basic_strategy

def hard_deviations(hand,dealer,truecount):
    total = hand.value()
    if truecount >= 5:
        if total == 15 and dealer == 'A':
            return "stand"
        
    if truecount >= 4:
        if total == 16 and dealer == 9:
            return 'stand'
        if total == 15 and dealer == 10:
            return 'stand'
        if total == 10 and dealer == 10 and len(hand.cards) == 2:
            return 'double'
        
    if truecount >= 3:
        if total == 16 and dealer == 'A':
            return 'stand'
        if total == 10 and dealer == 'A'  and len(hand.cards) == 2:
            return 'double'
        if total == 9 and dealer == 7  and len(hand.cards) == 2:
            return 'double'
        
    if truecount >= 2:
        if total == 12 and dealer == 13:
            return 'stand'
        if total == 8 and dealer == 6 and len(hand.cards) == 2:
            return 'double'
        
    if truecount >= 1:
        if total == 9 and dealer == 2 and len(hand.cards) == 2:
            return 'double'
        
    if truecount >= 0:
        if total == 16 and dealer == 10:
            return 'stand'
    
    if truecount <= 0:
        if total == 12 and dealer == 4:
            return 'hit'
    
    if truecount <= 1:
        if total == 13 and dealer == 2:
            return 'hit'
        
    return False
        
def soft_deviations(hand,dealer,truecount):
    total = hand.cards
    if 8 in total:
        if truecount >= 3 and dealer == 4:
            return 'double'
        if truecount >= 1 and dealer == 5:
            return 'double'
        if truecount <= 0 and dealer == 6:
            return 'stand'
    if 6 in total and truecount >=1 and dealer ==2:
        return 'double'
    return False
    
def split_deviations(hand,dealer,truecount):
    if not hand.is_split():
        return False
    value = card_value(hand.cards[0])
    if value == 10:
        if truecount >= 6 and dealer == 4:
            return True
        if truecount >= 5 and dealer == 5:
            return True
        if truecount >= 4 and dealer == 6:
            return True
    return False


def check_deviations(hand,dealer,total_hands,truecount):
    if split_deviations(hand,dealer,truecount) and hand.is_split() and len(total_hands) < 4:
            return "split"
    elif hand.is_soft():
        return soft_deviations(hand,dealer,truecount)
    elif hard_deviations(hand,dealer,truecount):
        return hard_deviations(hand,dealer,truecount)
    return basic_strategy(hand,dealer,total_hands)
