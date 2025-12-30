from Deck import Deck
from Hand import Hand 
from Strategy import basic_strategy
from utils import hand_value,truecountconversion
from Deviations import check_deviations #type: ignore
class Game:
    def __init__(self,ndeck,deckpen=0.75,S17 = False,deviations = True, bets = {}, RPH = 100):
        self.ndeck = ndeck
        self.deck = Deck(ndeck)
        self.deckpen = deckpen
        self.player_hands = []
        self.dealer = None
        self.S17 = S17
        self.Deviations = deviations
        self.bets = bets
        self.RPH = RPH
        self.bank = 0


    @property
    def truecount(self):
        return int(truecountconversion(self.deck.count,self.deck.decks_remaining()))


    def split(self,index):
        hand = self.player_hands[index]
        if not hand.is_split():
            return
        card1 = hand.cards[0]
        card2 = hand.cards[1]

        hand1 = Hand([card1,self.deck.draw()])
        hand2 = Hand([card2,self.deck.draw()])
        self.player_hands[index] = hand1
        self.player_hands.append(hand2)

    
    def deal(self):
        card1 = self.deck.draw()
        card2 = self.deck.draw()
        card3 = self.deck.draw()
        card4 = self.deck.draw()
        self.dealer = Hand([card2,card4])
        self.player_hands.append(Hand([card1,card3]))


    def play_hands(self):
        if self.dealer.is_blackjack():
            return
        if self.player_hands[0].is_blackjack():
            return
        dcard = self.dealer.cards[0]
        if basic_strategy(self.player_hands[0],dcard,self.player_hands) == "split_aces":
            self.split(0)
        else:  
            i = 0
            while i < len(self.player_hands):
                hand = self.player_hands[i]
                while not hand.stand:
                    if self.Deviations:
                        action = check_deviations(hand,dcard,self.player_hands,self.truecount)


                    if not action:
                        action = basic_strategy(hand,dcard, self.player_hands)
                    
                    if action == 'hit':
                        hand.hit(self.deck.draw())

                    elif action == 'double':
                        hand.hit(self.deck.draw())
                        hand.double = True
                        hand.stand = True

                    elif action == 'split':
                        self.split(i)
                        hand = self.player_hands[i]
                        continue

                    elif action == 'stand':
                        hand.stand = True

                i +=1

    def dealer_play(self):
        if self.player_hands[0].is_blackjack():
            return
        if not self.S17:
            if self.dealer.is_H17():
                self.dealer.hit(self.deck.draw())
        dhandval = self.dealer.value()
        while dhandval < 17:
            self.dealer.hit(self.deck.draw())
            dhandval = self.dealer.value()

    def settle_win(self):
        totals = [0,0,0] #win,lose,push

        if self.dealer.is_blackjack():
            if self.player_hands[0].is_blackjack():
                totals[2] = 1
                return totals
            else: 
                totals[1] = 1
                return totals
            
        if self.player_hands[0].is_blackjack():
            totals[0] = 1.5
            return totals
        
        dtotal = self.dealer.value()
        for hand in self.player_hands:
            doubled = hand.double
            ptotal = hand.value()
            if hand.is_bust():
                if doubled:
                    totals[1] += 2
                else:
                    totals[1] += 1
                continue
            if self.dealer.is_bust():
                if doubled:
                    totals[0] += 2
                else:
                    totals[0] += 1
                continue                     
            if ptotal > dtotal:
                if doubled:
                    totals[0] += 2
                else:
                    totals[0] += 1
            elif ptotal < dtotal:
                if doubled:
                    totals[1] += 2
                else:
                    totals[1] += 1
            elif ptotal == dtotal:
                totals[2] += 1
        return totals

    def payout(self,totals):
        if self.truecount <= (-3):
            self.bank += (self.bets[-3] * totals[0])
            self.bank -= (self.bets[-3] * totals[1])
        elif self.truecount >= 7:
            self.bank += (self.bets[7] * totals[0])
            self.bank -= (self.bets[7] * totals[1])

        else:
            self.bank += (self.bets[self.truecount] * totals[0])
            self.bank -= (self.bets[self.truecount] * totals[1])
        self.player_hands = []
        self.dealer = None


        
g = Game(2,0.75,False,False,{-3: 10, -2: 10, -1: 10, 0:10, 1:10,2:10, 3:10, 4:10, 5:10,6:10,7:10}, 100)
for i in range (1000000):
    g.deal()
    g.play_hands()
    #for _ in g.player_hands:
        #print(_.cards)
    g.dealer_play()
    #print(g.dealer.cards)
    g.payout(g.settle_win())
    #print(g.deck.count)
    #print(g.truecount)
    if len(g.deck.cards) <= (g.deckpen * 52):
            g.deck.shuffle() 
            #print("WHHOPPPEPEPE")
    #print(g.bank)
print(g.bank)