import tkinter as tk
import random

# Function to determine the winner
def play(user_choice):
    options = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(options)
    
    if user_choice == computer_choice:
        result = "It's a Tie!"
        color = "blue"
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Scissors" and computer_choice == "Paper") or \
         (user_choice == "Paper" and computer_choice == "Rock"):
        result = "You Win!"
        color = "green"
    else:
        result = "Computer Wins!"
        color = "red"
    
    label_computer.config(text=f"Computer chose: {computer_choice}")
    label_result.config(text=result, fg=color)

# Create main window
root = tk.Tk()
root.title("Length Converter App")
root.geometry("400x400")
root.config(bg="#e6f2ff")

# Title Label
label_title = tk.Label(root, text="Rock - Paper - Scissors Game", 
                       font=("Arial", 16, "bold"), bg="#e6f2ff", fg="#003366")
label_title.pack(pady=15)

# Instruction Label
label_instruction = tk.Label(root, text="Choose your option:", 
                             font=("Arial", 12), bg="#e6f2ff")
label_instruction.pack(pady=5)

# Frame for Buttons
frame_buttons = tk.Frame(root, bg="#e6f2ff")
frame_buttons.pack(pady=10)

# Buttons for user choices
btn_rock = tk.Button(frame_buttons, text="Rock", width=10, font=("Arial", 12, "bold"), 
                     bg="#99ccff", command=lambda: play("Rock"))
btn_rock.grid(row=0, column=0, padx=10)

btn_paper = tk.Button(frame_buttons, text="Paper", width=10, font=("Arial", 12, "bold"), 
                      bg="#99ff99", command=lambda: play("Paper"))
btn_paper.grid(row=0, column=1, padx=10)

btn_scissors = tk.Button(frame_buttons, text="Scissors", width=10, font=("Arial", 12, "bold"), 
                         bg="#ffcc99", command=lambda: play("Scissors"))
btn_scissors.grid(row=0, column=2, padx=10)

# Label to show computer's choice
label_computer = tk.Label(root, text="Computer chose: ", font=("Arial", 12), bg="#e6f2ff")
label_computer.pack(pady=10)

# Result label
label_result = tk.Label(root, text="", font=("Arial", 14, "bold"), bg="#e6f2ff")
label_result.pack(pady=10)

# Run the application
root.mainloop()
