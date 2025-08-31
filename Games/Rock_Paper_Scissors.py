import random
import tkinter as tk
from tkinter import *

userchoice = ()


def game():
    print('Welcome to Rock, Paper, Scissors 🪨📄✂ Vs The Computer')
    r = tk.Toplevel()
    r.title("Rock, Paper, Scissors")

    def rock_clicked():
        global userchoice
        userchoice = 1
        play_game()

    def paper_clicked():
        global userchoice
        userchoice = 2
        play_game()

    def scissors_clicked():
        global userchoice
        userchoice = 3
        play_game()

    rock = tk.Button(r, text='Rock 🪨', width=10, command=rock_clicked, activebackground='black', activeforeground='black')
    rock.pack()
    paper = tk.Button(r, text='Paper 📃', width=10, command=paper_clicked, activebackground='white', activeforeground='black')
    paper.pack()
    scissors = tk.Button(r, text='Scissors ✂️', width=10, command=scissors_clicked, activebackground='grey', activeforeground='black')
    scissors.pack()
    entry = tk.Entry(r, selectbackground="red", selectforeground="blue")
    entry.pack()

    def play_game():
        compchoice = random.randint(1, 3)
        if userchoice == 1 and compchoice == 2:
            print("The computer chose Paper")
            print('🚨 The computer wins 🚨')
        elif userchoice == 1 and compchoice == 1:
            print("The computer chose Rock")
            print('½ It\'s a draw ½')
        elif userchoice == 1 and compchoice == 3:
            print('The computer chose Scissors')
            print('🏆 You win!! 🏆')
        elif userchoice == 2 and compchoice == 1:
            print('The computer chose Rock')
            print('🏆 You win!! 🏆')
        elif userchoice == 3 and compchoice == 1:
            print('The computer chose Rock')
            print('🚨 The computer wins 🚨')
        elif userchoice == 2 and compchoice == 3:
            print('The computer chose Scissors')
            print('🚨 The computer wins 🚨')
        elif userchoice == 3 and compchoice == 2:
            print('The computer chose Paper')
            print('🏆 You win!! 🏆')
        elif userchoice == 2 and compchoice == 2:
            print('The computer chose Paper')
            print('½ It\'s a draw ½')
        elif userchoice == 3 and compchoice == 3:
            print('The computer chose Scissors')
            print('½ It\'s a draw ½')
    
    quit = tk.Button(r, text="🚫Quit🚫", command=r.destroy)
    quit.pack()

def com():
    r = tk.Tk()
    r.title("Comments")

    T = tk.Text(r, height=2, width=40) 
    T.pack()

    hehehe = "Write Your Score: Wins/Total: and stand a chance to meet me"
    T.insert(tk.END, hehehe) 

    b2 = tk.Button(r, text="Exit", command=r.destroy)
    b2.pack()



    r.mainloop()

game()

win = tk.Toplevel()
T = Text(win, height = 6, width = 53) 
hehehe = """Comments: """
b2 = Button(win, text = "Exit", 
			command = win.destroy) 
T.pack() 
b2.pack() 
T.insert(tk.END, hehehe) 
tk.mainloop() 