import tkinter as tk
from datetime import date
from tkinter import messagebox

# Function to calculate age
def calculate_age():
    try:
        name = name_entry.get()
        day = int(day_entry.get())
        month = int(month_entry.get())
        year = int(year_entry.get())

        today = date.today()
        age = today.year - year - ((today.month, today.day) < (month, day))

        message = f"Hello {name}! You are {age} years old."
        result_label.config(text=message, fg="#004b23")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numeric values for date, month, and year.")

# Create main window
window = tk.Tk()
window.title("Age Calculator App")
window.geometry("400x400")
window.config(bg="#e6f4ea")  # light green background

# Title Label
title_label = tk.Label(window, text="Age Calculator", font=("Arial", 14, "bold"), bg="#95d5b2", fg="#000000", pady=10)
title_label.pack(fill="x")

# Frame for input fields (to arrange side by side neatly)
frame = tk.Frame(window, bg="#e6f4ea")
frame.pack(pady=20)

# Name
tk.Label(frame, text="Name:", bg="#e6f4ea", font=("Arial", 10)).grid(row=0, column=0, padx=10, pady=5, sticky="e")
name_entry = tk.Entry(frame, width=25)
name_entry.grid(row=0, column=1, padx=10, pady=5)

# Day
tk.Label(frame, text="Date:", bg="#e6f4ea", font=("Arial", 10)).grid(row=1, column=0, padx=10, pady=5, sticky="e")
day_entry = tk.Entry(frame, width=25)
day_entry.grid(row=1, column=1, padx=10, pady=5)

# Month
tk.Label(frame, text="Month:", bg="#e6f4ea", font=("Arial", 10)).grid(row=2, column=0, padx=10, pady=5, sticky="e")
month_entry = tk.Entry(frame, width=25)
month_entry.grid(row=2, column=1, padx=10, pady=5)

# Year
tk.Label(frame, text="Year:", bg="#e6f4ea", font=("Arial", 10)).grid(row=3, column=0, padx=10, pady=5, sticky="e")
year_entry = tk.Entry(frame, width=25)
year_entry.grid(row=3, column=1, padx=10, pady=5)

# Button
calc_button = tk.Button(window, text="Calculate Age", command=calculate_age, bg="#74c69d", fg="black", font=("Arial", 10, "bold"))
calc_button.pack(pady=15)

# Result Label
result_label = tk.Label(window, text="", bg="#e6f4ea", font=("Arial", 11, "italic"))
result_label.pack(pady=10)

# Run the main loop
window.mainloop()
