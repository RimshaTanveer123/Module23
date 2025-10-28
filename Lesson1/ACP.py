import tkinter as tk
from tkinter import messagebox

# Function to calculate the product
def calculate_product():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        product = num1 * num2
        result_text.delete(1.0, tk.END)
        result_text.insert(tk.END, f"The product of {num1} and {num2} is: {product}")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numbers!")

# Create main window
window = tk.Tk()
window.title("Getting Started with Widgets")
window.geometry("400x300")
window.config(bg="#dff6ff")  # light blue background

# Description label
desc_label = tk.Label(
    window,
    text="This app multiplies two numbers entered by the user.",
    bg="#dff6ff",
    fg="#000000",
    font=("Arial", 10, "bold")
)
desc_label.pack(pady=10)

# Labels for inputs
label1 = tk.Label(window, text="Enter first number:", bg="#d0f0c0", font=("Arial", 10))
label1.pack(pady=5)
entry1 = tk.Entry(window, width=25)
entry1.pack()

label2 = tk.Label(window, text="Enter second number:", bg="#d0f0c0", font=("Arial", 10))
label2.pack(pady=5)
entry2 = tk.Entry(window, width=25)
entry2.pack()

# Button to calculate
calc_button = tk.Button(window, text="Calculate Product", command=calculate_product, bg="#b5e48c", font=("Arial", 10, "bold"))
calc_button.pack(pady=10)

# Text box for result
result_text = tk.Text(window, height=4, width=40, bg="#fff3b0")
result_text.pack(pady=10)

# Run the application
window.mainloop()
