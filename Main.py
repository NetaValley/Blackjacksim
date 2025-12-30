import tkinter as tk
from tkinter import ttk
from Deck import Deck
from Hand import Hand 
from Strategy import basic_strategy
from utils import hand_value,truecountconversion
from Deviations import check_deviations #type: ignore
from Game import Game
from Layout import create_game

def main():
    def blackjack_game(rules):
        g = Game(rules["num_decks"],rules["deck_pen"], rules["S17"], rules["deviation_check"], rules["bets"],rules["RPH"])
        for _ in range (1000*g.RPH):
            g.deal()
            g.play_hands()
            g.dealer_play()
            g.payout(g.settle_win())
            if len(g.deck.cards) <= (g.deckpen * 52):
                g.deck.shuffle() 
        print (g.bank)
    create_game(blackjack_game)
main()