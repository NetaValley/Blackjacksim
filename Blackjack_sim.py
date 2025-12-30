import random


def MakeDeck(amountOfDecks):
    ranks = ['A', 2, 3, 4, 5, 6, 7, 8, 9, 10,'J','Q','K']
    deck = []

    for _ in range(amountOfDecks):
        for _ in range(4):        # 4 suits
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

def all_integers(lst):
    return all(isinstance(x, int) for x in lst)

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




class Game:
    def __init__(self, nDecks,chips=0, min_bet=0):
        self.deck = MakeDeck(nDecks)
        self.chips = chips
        self.min_bet = min_bet
        self.dhand = []
        self.phand = []
        self.shand = []
        self.loss = 0
        return
    
    def deal(self):
        self.phand.append(self.deck.pop())
        self.dhand.append(self.deck.pop())
        self.phand.append(self.deck.pop())
        self.dhand.append(self.deck.pop())
        return

    def CheckBlackjack(self):
        

    def Check_hand(self):
        if self.DBlackjack():
                    if not self.PBlackjack():
                        return "Bust"
                    else:
                        return "Push"
        elif self.PBlackjack():
            return "Blackjack"
        all_hands = [self.phand] + self.shand
        i = 0
        card = card_value(self.dhand[0])
        while i < len(all_hands):
            hand = all_hands[i]
            while True:
                if card_value(hand[0]) == card_value(hand[1]) and len(all_hands) < 4 and len(hand) == 2:
                    all_hands = self.split(i)
                    hand = all_hands[i] 
                    continue

                elif "A" in hand and len(hand) == 2:
                    if 9 in hand:
                        break
                    elif 8 in hand:
                        if card == 6:
                            self.doubledown(hand)
                            break
                        else: 
                            break
                    elif 7 in hand:
                        if 2 <= card <= 6:
                            self.doubledown(hand)
                            break
                        elif card == 7 or card == 8:
                            break
                        else:
                            self.hit(hand)
                            continue
                    elif 6 in hand:
                        if 3 <= card <= 6:
                            self.doubledown(hand)
                            break
                        else:
                            self.hit(hand)
                            continue
                    elif 5 in hand or 4 in hand:
                        if 4 <= card <= 6:
                            self.doubledown(hand)
                            break
                        else:
                            self.hit(hand)
                            continue
                    elif 3 in hand or 2 in hand:
                        if card == 5 or card == 6:
                            self.doubledown(hand)
                            break
                        else: 
                            self.hit(hand)
                            continue

                else:
                    tp = hand_value(hand)
                    if tp >= 17:
                        break
                    elif 13 <= tp <= 16:
                        if card in range (2,7):
                            break
                        else: 
                            self.hit(hand)
                            continue
                    elif tp == 12:
                        if card in range(4,7):
                            break
                        else:
                            self.hit(hand)
                            continue
                    elif tp == 11:
                        self.doubledown(hand)
                        break
                    elif tp == 10:
                        if card in range(2,10):
                            self.doubledown(hand)
                            break
                        else:
                            self.hit(hand)
                            continue
                    elif tp == 9:
                        if card in range(3,7):
                            self.doubledown(hand)
                            break
                        else:
                            self.hit(hand)
                            continue

                
            i += 1
        
            
    def check_bust(self):
        if hand_value(self.phand) > 21:
            return True
        else:
            return False    

    def Lose(self):
        self.loss +=1 
        return
    
    def Push(self):
        return
            
    
    def hit(self,hand):
        hand.append(self.deck.pop())
    
    
    def doubledown(self,hand):
        hand.append(self.deck.pop())
    
    def split(self, hand_index=0):
        all_hands = [self.phand] + self.shand
        if len(all_hands) >= 4:
            return all_hands
        hand_to_split = all_hands[hand_index]

        if card_value(hand_to_split[0]) != card_value(hand_to_split[1]):
            return all_hands


        card1 = hand_to_split[0]
        card2 = hand_to_split[1]

        new_hand1 = [card1, self.deck.pop()]
        new_hand2 = [card2, self.deck.pop()]

        all_hands[hand_index] = new_hand1
        all_hands.append(new_hand2)
        self.phand = all_hands[0]
        self.shand = all_hands[1:]
        
        return all_hands

    
    def PBlackjack(self):
        return 'A' in self.phand and any(card in ('J', 'Q', 'K', 10) for card in self.phand)
        
        
    def DBlackjack(self):
        return 'A' in self.dhand and any(card in ('J', 'Q', 'K', 10) for card in self.dhand)
    
    def PBlackjackPayout(self):
        return
    
    

