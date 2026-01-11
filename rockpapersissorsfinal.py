from tkinter import *
import tkinter.font as f
import random

pscore = 0
cscore = 0
options = ["rock", "paper", "scissors"]

def rps(pchoice):
    global pscore, cscore
    cchoice = random.choice(options)

    playerchoice.config(text=pchoice)
    computerchoice.config(text=cchoice)

    if pchoice == cchoice:
        text2.config(text="It was a tie")
    elif (pchoice == "rock" and cchoice == "scissors") or \
         (pchoice == "paper" and cchoice == "rock") or \
         (pchoice == "scissors" and cchoice == "paper"):
        text2.config(text="You Win!")
        pscore += 1
    else:
        text2.config(text="You Lose!")
        cscore += 1

    plscore.config(text=pscore)
    coscore.config(text=cscore)

root = Tk()
root.title("Rock, Paper, Scissors")

headingfont = f.Font(family="Times New Roman", size=25, weight="bold")

texthd = Label(root, text="Rock, Paper, Scissors", font=headingfont, bg="green", fg="white")
texthd.pack(pady=10)

text2 = Label(root, text="Let's start the game...", font=("Arial", 18), bg="lightyellow")
text2.pack(pady=5)

text3 = Label(root, text="Choose an option:", font=("Arial", 16))
text3.pack(pady=5)

# Buttons
b1 = Button(root, text="Rock", width=15, bg="lightgrey", command=lambda: rps("rock"))
b1.pack(pady=3)

b2 = Button(root, text="Paper", width=15, bg="lightpink", command=lambda: rps("paper"))
b2.pack(pady=3)

b3 = Button(root, text="Scissors", width=15, bg="lightblue", command=lambda: rps("scissors"))
b3.pack(pady=3)

# Frame for results & score
f1 = Frame(root)
f1.pack(pady=10)

yourchoice = Label(f1, text="You selected:")
yourchoice.grid(row=0, column=0)
playerchoice = Label(f1, text="")
playerchoice.grid(row=0, column=1)

compchoice = Label(f1, text="Computer selected:")
compchoice.grid(row=1, column=0)
computerchoice = Label(f1, text="")
computerchoice.grid(row=1, column=1)

playerscore = Label(f1, text="Your score:")
playerscore.grid(row=0, column=2)
computerscore = Label(f1, text="Computer score:")
computerscore.grid(row=1, column=2)

plscore = Label(f1, text="0")
plscore.grid(row=0, column=3)

coscore = Label(f1, text="0")
coscore.grid(row=1, column=3)

root.mainloop()


