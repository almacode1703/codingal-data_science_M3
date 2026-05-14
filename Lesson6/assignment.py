import random
from tkinter import *

# ==============================
# Create Main Window
# ==============================

root = Tk()
root.title("Rock Paper Scissor")
root.geometry("500x450")
root.config(bg="lightyellow")

# ==============================
# Choices
# ==============================

choices = ["Rock", "Paper", "Scissor"]

# ==============================
# Function to Play Game
# ==============================

def play(user_choice):

    computer_choice = random.choice(choices)

    # Display choices
    user_choice_label.config(text="You chose: " + user_choice)
    computer_choice_label.config(text="Computer chose: " + computer_choice)

    # Game logic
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

    # Show result
    result_label.config(text=result)

# ==============================
# Heading
# ==============================

title_label = Label(
    root,
    text="Rock Paper Scissor Game",
    font=("Arial", 22, "bold"),
    bg="lightyellow",
    fg="darkblue"
)

title_label.pack(pady=20)

# ==============================
# Buttons Frame
# ==============================

button_frame = Frame(root, bg="lightyellow")
button_frame.pack(pady=20)

# Rock Button
rock_button = Button(
    button_frame,
    text="Rock",
    width=12,
    font=("Arial", 14),
    command=lambda: play("Rock")
)

rock_button.grid(row=0, column=0, padx=10)

# Paper Button
paper_button = Button(
    button_frame,
    text="Paper",
    width=12,
    font=("Arial", 14),
    command=lambda: play("Paper")
)

paper_button.grid(row=0, column=1, padx=10)

# Scissor Button
scissor_button = Button(
    button_frame,
    text="Scissor",
    width=12,
    font=("Arial", 14),
    command=lambda: play("Scissor")
)

scissor_button.grid(row=0, column=2, padx=10)

# ==============================
# Labels
# ==============================

user_choice_label = Label(
    root,
    text="You chose: ",
    font=("Arial", 14),
    bg="lightyellow"
)

user_choice_label.pack(pady=10)

computer_choice_label = Label(
    root,
    text="Computer chose: ",
    font=("Arial", 14),
    bg="lightyellow"
)

computer_choice_label.pack(pady=10)

result_label = Label(
    root,
    text="",
    font=("Arial", 18, "bold"),
    fg="green",
    bg="lightyellow"
)

result_label.pack(pady=20)

# ==============================
# Exit Button
# ==============================

exit_button = Button(
    root,
    text="Exit",
    font=("Arial", 12),
    command=root.destroy
)

exit_button.pack(pady=10)

# ==============================
# Run Window
# ==============================

root.mainloop()