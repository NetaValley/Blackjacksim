import tkinter as tk
from tkinter import ttk


def create_game(on_submit):
    root = tk.Tk()
    def submit():
        Rules = {
        "num_decks": int(Cnum_decks.get()),
        "deck_pen": float(Cdeck_pen.get()),
        "S17": RS17var.get(),
        "deviation_check": Vdeviations.get(),
        "bets": {tc: int(entry.get()) for tc, entry in Entries.items()},
        "RPH": int(Enum_rounds.get()) }
        on_submit(Rules)
        root.destroy()

    root.geometry("500x475")
    root.title("Blackjack Simulation")
    Lmain_title = tk.Label(root, text = "BlackJack Simulation", font=("Helvetica", 32, "bold underline"))
    Lmain_title.grid(row = 0, column = 0, padx = 10, pady = (30,0))

    Lgame_rules = tk.Label(root, text = "Game Rules", font=("Helvetica", 16, "bold underline"))
    Lgame_rules.grid(row = 1, column = 0, sticky = 'w', padx = 10, pady = (30,0))

    Lnum_decks = tk.Label(root, text = "Enter Number of Decks:", font=("Helvetica", 12))
    Lnum_decks.grid(row = 2, column = 0, sticky = 'w', padx = 10, pady = (15,0))
    Boxnum_decks = [1,2,6,8]
    Cnum_decks = ttk.Combobox(root,values =Boxnum_decks)
    Cnum_decks.grid(row = 3, column = 0, sticky = 'w', padx = 10)
    Cnum_decks.current(2)

    Ldeck_pen = tk.Label(root, text = "Choose Deck Penetration:", font=("Helvetica", 12))
    Ldeck_pen.grid(row = 4, column = 0, sticky = 'w', padx = 10, pady = (15,0))
    Boxdeck_pen = [0.5,0.75,1,1.5,2]
    Cdeck_pen = ttk.Combobox(root,values = Boxdeck_pen)
    Cdeck_pen.grid(row = 5, column = 0, sticky = 'w', padx = 10)
    Cdeck_pen.current(1)

    RS17frame = tk.Frame(root)
    RS17frame.grid(row = 6,column = 0,sticky = 'w',pady = (20,0))
    RS17var = tk.IntVar()
    RS17var.set(1)
    RS17 = tk.Radiobutton(RS17frame, text = "S17", variable= RS17var, value = 2,font=("Helvetica", 12))
    RH17 = tk.Radiobutton(RS17frame, text = "H17", variable= RS17var, value = 1,font=("Helvetica", 12))
    RH17.grid(row = 0, column = 0,sticky = 'w', padx = 10)
    RS17.grid(row = 0, column = 1,sticky = 'w')

    Vdeviations = tk.BooleanVar()
    CDeviations = tk.Checkbutton(root, text="Deviations", variable=Vdeviations ,onvalue=True,offvalue=False, font=("Helvetica", 12))
    CDeviations.grid(row = 7, column = 0, sticky = 'w', padx = 10, pady =(20,0))
    Vdeviations.set(True)

    Fcount = tk.Frame(root)
    Fcount .grid(row = 8, column = 0, sticky = 'w', pady = (20,0))
    Lcounttitle = tk.Label(Fcount,text = "Bets by Count", font=("Helvetica", 12, "underline"))
    Lcounttitle.grid(row = 0, column = 0,sticky = 'w', padx = 10, pady = (15,0))
    Entries = {}
    true_counts = range(-3,8)
    for i, tc in enumerate(true_counts, start=1):
        Lcount = tk.Label(Fcount,text = str(tc), font=("Helvetica", 12))
        Lcount.grid(row = i, column = 0,sticky = 'w', padx = 10, pady = (15,0))
        Ecount = tk.Entry (Fcount, font=("Helvetica", 12), width = 3)
        Ecount.insert(0,"0")
        Ecount.grid(row = i, column = 0, sticky= 'e', padx = 40, pady = (15,0))
        Entries[tc] = Ecount

    Frounds = tk.Frame(root)
    Frounds.grid(row = 9, column = 0, sticky = 'w', pady = (20,0))
    Lnum_rounds = tk.Label(Frounds, text = "Rounds per hour", font=("Helvetica", 12))
    Lnum_rounds.grid(row = 9, column = 0,sticky = 'w', padx = 10, pady = (15,0))
    Enum_rounds = tk.Entry(Frounds, font=("Helvetica", 12), width = 5)
    Enum_rounds.insert(0,"100")
    Enum_rounds.grid(row = 9, column = 1, sticky ='w', pady = (15,0))
    

    submit_button = tk.Button(root, text="Submit", command=submit, font = ("Helvetica", 12)) 
    submit_button.grid(row = 10, column = 0, sticky = 'w', padx = 10, pady = (40,0))

    root.mainloop()













