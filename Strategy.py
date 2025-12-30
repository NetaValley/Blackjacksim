from utils import hand_value,card_value # type: ignore


def hard_total(hand,dealer):
    total = hand.value()
    if total >= 17:
        return "stand"
    if total >= 13:
        return "stand" if dealer in (2, 3, 4, 5, 6) else "hit"
    if total == 12:
        return "stand" if dealer in (4, 5, 6) else "hit"
    if total == 11:
        return "double" if len(hand.cards) == 2 else "hit"
    if total == 10:
        return "double" if dealer in range(2,10) and len(hand.cards) == 2 else "hit"
    if total == 9:
        return "double" if dealer in (3, 4, 5, 6) and len(hand.cards) == 2 else "hit"
    return "hit"

            
def soft_total(hand,dealer):
    total = hand.cards
    if 9 in total:
        return "stand"
    if 8 in total:
        return "double" if dealer == 6 else "stand"
    if 7 in total:
        if dealer in range(2,7):
            return 'double'
        if dealer in (7,8):
            return 'stand' 
        else:
            return 'hit'
    if 6 in total:
        return 'double' if dealer in (3,4,5,6) else 'hit'
    if 5 in total or 4 in total:
        return 'double' if dealer in (4,5,6) else 'hit'
    if 3 in total or 2 in total:
        return 'double' if dealer in (4,5) else 'hit'
    return "stand"
    
def split_total(hand,dealer):
    value = card_value(hand.cards[0])
    if value == 11 or value == 8:
        return True
    if value == 9:
        return dealer in (2,3,4,5,6,8,9)
    if value == 7:
        return dealer in range(2,8) 
    if value == 6:
        return dealer in range(2,7)
    if value == 4:
        return dealer in (5,6)
    if value == 3 or value == 2:
        return dealer in range(2,8)
    return False
    

def basic_strategy(hand,dealer,total_hands):
    if hand.is_split() and split_total(hand,dealer) and len(total_hands) < 4:
        if 'A' in hand.cards:
            return "split_aces"
        else:
            return "split"
    if hand.is_soft():
        return soft_total(hand,dealer)
    return hard_total(hand,dealer)

