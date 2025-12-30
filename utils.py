import random
from math import ceil

def make_deck(amountOfDecks):
    ranks = ['A', 2, 3, 4, 5, 6, 7, 8, 9, 10,'J','Q','K']
    deck = []

    for _ in range(amountOfDecks):
        for _ in range(4):
            deck.extend(ranks)

    random.shuffle(deck)
    return deck


def card_value(card):
    if card in ('J','Q','K'):
        return 10
    elif card == 'A':
        return 11
    else:
        return card
    
def hand_value(hand):
    total = 0
    aces = 0
    for card in hand:
        if card in ('J','Q','K'):
            total += 10
        elif card == 'A':
            total += 11
            aces += 1
        else:
            total += card

    while total > 21 and aces > 0:
        total -= 10
        aces -= 1

    return total

def truecountconversion(count,ndecks):
    if count > 0:
        return count // ndecks
    elif count < 0:
        return ceil(count / ndecks)
    elif count == 0:
        return 0
    
