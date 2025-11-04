# Rock, Paper, Scissors Game
from tkinter import *
import random

w = Tk()
w.title("Rock Paper Scissors")
w.geometry("600x400")
w.config(bg="#F4F754")
w.resizable(width=False, height=False)

choices = ["Rock", "Paper", "Scissors"]
player_name = ""

# ENTER NAME
def start_game():
    global player_name
    player_name = name_entry.get().strip()
    if player_name == "":
        name_label.config(text="⚠️ Please enter your name!", fg="red")
        return
    # Hide name input widgets
    name_label.pack_forget()
    name_entry.pack_forget()
    start_btn.pack_forget()
    show_game_ui()

# Main game
def play(user_choice):
    computer_choice = random.choice(choices)
    comp_label.config(text=f"Computer chose: {computer_choice}")
    
    # Determine winner
    if user_choice == computer_choice:
        result_label.config(text=f"😐 It's a Tie, {player_name}!", fg="blue")
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result_label.config(text=f"🎉 You Win, {player_name}!", fg="green")
    else:
        result_label.config(text=f"💀 HAHA..You Lose, {player_name}!", fg="red")

# Show game UI after entering name
def show_game_ui():
    title_label.pack(pady=20)
    instr_label.pack(pady=5)
    btn_frame.pack(pady=20)
    comp_label.pack(pady=10)
    result_label.pack(pady=20)

# Player name
name_label = Label(w, text="Enter your name:", font=("Arial", 14), bg="#F4F754")
name_label.pack(pady=20)

name_entry = Entry(w, font=("Arial", 14), width=25)
name_entry.pack(pady=10)

start_btn = Button(w, text="Start Game 🎮", font=("Arial", 14, "bold"), bg="#4CAF50", fg="white", command=start_game)
start_btn.pack(pady=10)

# Game widgets 
title_label = Label(w, text="✊ Rock – ✋ Paper – ✌️ Scissors", 
                    font=("Arial", 20, "bold"), bg="#F4F754", fg="#333")

instr_label = Label(w, text="Choose your move:", 
                    font=("Arial", 14), bg="#F4F754", fg="#444")

btn_frame = Frame(w, bg="#F4F754")

rock_btn = Button(btn_frame, text="✊ Rock", font=("Arial", 14), width=10, bg="#FFB5A7", command=lambda: play("Rock"))
rock_btn.grid(row=0, column=0, padx=10)

paper_btn = Button(btn_frame, text="✋ Paper", font=("Arial", 14), width=10, bg="#B5EAD7", command=lambda: play("Paper"))
paper_btn.grid(row=0, column=1, padx=10)

scissors_btn = Button(btn_frame, text="✌️ Scissors", font=("Arial", 14), width=10, bg="#C7CEEA", command=lambda: play("Scissors"))
scissors_btn.grid(row=0, column=2, padx=10)

comp_label = Label(w, text="Computer chose: ?", font=("Arial", 14), bg="#F4F754")
result_label = Label(w, text="", font=("Arial", 18, "bold"), bg="#F4F754")

w.mainloop()
