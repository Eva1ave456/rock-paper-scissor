import tkinter as tk
import random

win = tk.Tk()
win.title("RPS")

def play(u):
    c = random.choice(["Rock","Paper","Scissors"])
    if u == c: r="Tie"
    elif (u=="Rock" and c=="Scissors") or (u=="Paper" and c=="Rock") or (u=="Scissors" and c=="Paper"):
        r="You Win"
    else: r="Bot Wins"
    lbl.config(text=f"You: {u}\nComputer: {c}\n{r}")

tk.Label(win,text="Rock Paper Scissors").pack()
for i in ["Rock","Paper","Scissors"]:
    tk.Button(win,text=i,command=lambda x=i: play(x)).pack()

lbl = tk.Label(win)
lbl.pack()

win.mainloop()
