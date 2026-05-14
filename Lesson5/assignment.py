import random
from tkinter import *

# Main Window
root = Tk()
root.title("Rock Paper Scissor Game")
root.geometry("500x400")
root.config(bg="lightblue")

# Choices
choices = ["Rock", "Paper", "Scissor"]

# Function to play game
def play(user_choice):

    computer_choice = random.choice(choices)

    # Show choices
    user_label.config(text="You chose: " + user_choice)
    computer_label.config(text="Computer chose: " + computer_choice)

    # Decide winner
    if user_choice == computer_choice:
        result = "It's a Tie!"

    elif (
        (user_choice == "Rock" and computer_choice == "Scissor") or
        (user_choice == "Paper" and computer_choice == "Rock") or
        (user_choice == "Scissor" and computer_choice == "Paper")
    ):
        result = "You Win!"

    else:
        result = "Computer Wins!"

    result_label.config(text=result)


# Heading
title_label = Label(
    root,
    text="Rock Paper Scissor",
    font=("Arial", 22, "bold"),
    bg="lightblue"
)
title_label.pack(pady=20)

# Buttons Frame
button_frame = Frame(root, bg="lightblue")
button_frame.pack(pady=20)

# Rock Button
rock_button = Button(
    button_frame,
    text="Rock",
    font=("Arial", 14),
    width=10,
    command=lambda: play("Rock")
)
rock_button.grid(row=0, column=0, padx=10)

# Paper Button
paper_button = Button(
    button_frame,
    text="Paper",
    font=("Arial", 14),
    width=10,
    command=lambda: play("Paper")
)
paper_button.grid(row=0, column=1, padx=10)

# Scissor Button
scissor_button = Button(
    button_frame,
    text="Scissor",
    font=("Arial", 14),
    width=10,
    command=lambda: play("Scissor")
)
scissor_button.grid(row=0, column=2, padx=10)

# User Choice Label
user_label = Label(
    root,
    text="You chose: ",
    font=("Arial", 14),
    bg="lightblue"
)
user_label.pack(pady=10)

# Computer Choice Label
computer_label = Label(
    root,
    text="Computer chose: ",
    font=("Arial", 14),
    bg="lightblue"
)
computer_label.pack(pady=10)

# Result Label
result_label = Label(
    root,
    text="",
    font=("Arial", 18, "bold"),
    fg="darkblue",
    bg="lightblue"
)
result_label.pack(pady=20)

# Run Window
root.mainloop()