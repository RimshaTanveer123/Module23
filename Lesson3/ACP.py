import tkinter as tk
from tkinter import messagebox

# Function to convert length
def convert_length():
    try:
        meters = float(entry_meters.get())
        centimeters = meters * 100
        inches = meters * 39.37
        feet = meters * 3.281

        result_text.delete(1.0, tk.END)
        result_text.insert(tk.END, f"{meters} meters =\n"
                                   f"{centimeters:.2f} centimeters\n"
                                   f"{inches:.2f} inches\n"
                                   f"{feet:.2f} feet")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number!")

# Create main window
window = tk.Tk()
window.title("Length Converter App")
window.geometry("400x400")
window.config(bg="#e3f2fd")  # light blue background

# Title label
title_label = tk.Label(window, text="Length Converter", font=("Arial", 14, "bold"), bg="#90caf9", fg="black", pady=10)
title_label.pack(fill="x")

# Description label
desc_label = tk.Label(window, text="Convert length from meters to cm, inches, and feet", bg="#e3f2fd", font=("Arial", 10))
desc_label.pack(pady=10)

# Input label and entry
label_meters = tk.Label(window, text="Enter length in meters:", bg="#e3f2fd", font=("Arial", 10))
label_meters.pack(pady=5)
entry_meters = tk.Entry(window, width=25)
entry_meters.pack(pady=5)

# Button to convert
convert_button = tk.Button(window, text="Convert", command=convert_length, bg="#64b5f6", fg="black", font=("Arial", 10, "bold"))
convert_button.pack(pady=15)

# Result text box
result_text = tk.Text(window, height=6, width=40, bg="#fff9c4", font=("Arial", 10))
result_text.pack(pady=10)

# Run the window
window.mainloop()
