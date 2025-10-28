import tkinter as tk
from tkinter import messagebox

# Function to calculate simple and compound interest
def calculate_interest():
    try:
        principal = float(entry_principal.get())
        time = float(entry_time.get())
        rate = float(entry_rate.get())

        # Simple Interest
        si = (principal * time * rate) / 100

        # Compound Interest
        ci = principal * ((1 + rate / 100) ** time) - principal

        label_result_si.config(text=f"Simple Interest: ₹{si:.2f}")
        label_result_ci.config(text=f"Compound Interest: ₹{ci:.2f}")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numeric values.")

# Create main window
root = tk.Tk()
root.title("Age Calculator App")
root.geometry("400x400")
root.configure(bg="#e6f2ff")  # light blue background

# Title Label
title_label = tk.Label(root, text="Interest Calculator", font=("Arial", 16, "bold"), bg="#e6f2ff", fg="#003366")
title_label.pack(pady=10)

# Frame for entries
frame = tk.Frame(root, bg="#e6f2ff")
frame.pack(pady=10)

# Principal
label_principal = tk.Label(frame, text="Principal (₹):", bg="#e6f2ff", fg="#000000", font=("Arial", 12))
label_principal.grid(row=0, column=0, padx=10, pady=5, sticky="e")
entry_principal = tk.Entry(frame, width=20)
entry_principal.grid(row=0, column=1, padx=10, pady=5)

# Time
label_time = tk.Label(frame, text="Time (years):", bg="#e6f2ff", fg="#000000", font=("Arial", 12))
label_time.grid(row=1, column=0, padx=10, pady=5, sticky="e")
entry_time = tk.Entry(frame, width=20)
entry_time.grid(row=1, column=1, padx=10, pady=5)

# Rate of Interest
label_rate = tk.Label(frame, text="Rate of Interest (%):", bg="#e6f2ff", fg="#000000", font=("Arial", 12))
label_rate.grid(row=2, column=0, padx=10, pady=5, sticky="e")
entry_rate = tk.Entry(frame, width=20)
entry_rate.grid(row=2, column=1, padx=10, pady=5)

# Calculate Button
btn_calculate = tk.Button(root, text="Calculate Interest", bg="#99ccff", fg="black", font=("Arial", 12, "bold"), command=calculate_interest)
btn_calculate.pack(pady=15)

# Result Labels
label_result_si = tk.Label(root, text="Simple Interest: ₹0.00", bg="#e6f2ff", fg="#004080", font=("Arial", 12, "bold"))
label_result_si.pack(pady=5)

label_result_ci = tk.Label(root, text="Compound Interest: ₹0.00", bg="#e6f2ff", fg="#004080", font=("Arial", 12, "bold"))
label_result_ci.pack(pady=5)

# Run the application
root.mainloop()
