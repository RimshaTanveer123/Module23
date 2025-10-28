import tkinter as tk

# Function to check password strength
def check_strength():
    password = entry_password.get()
    length = len(password)
    
    if length <= 5:
        strength = "Weak"
        color = "red"
    elif 6 <= length <= 8:
        strength = "Medium"
        color = "yellow"
    elif 9 <= length <= 12:
        strength = "Strong"
        color = "lightgreen"
    else:
        strength = "Very Strong"
        color = "darkgreen"
    
    label_result.config(text=f"Password Strength: {strength}", fg=color)

# Create main window
root = tk.Tk()
root.title("Length Converter App")
root.geometry("400x400")
root.config(bg="#e6f2ff")  # light blue background

# Title label
label_title = tk.Label(root, text="Password Strength Checker", font=("Arial", 16, "bold"), bg="#e6f2ff", fg="#003366")
label_title.pack(pady=15)

# Input label and entry
label_password = tk.Label(root, text="Enter Password:", font=("Arial", 12), bg="#e6f2ff", fg="#000000")
label_password.pack(pady=5)
entry_password = tk.Entry(root, width=30, show="*")
entry_password.pack(pady=5)

# Button to check strength
btn_check = tk.Button(root, text="Check Strength", command=check_strength, font=("Arial", 12, "bold"), bg="#99ccff", fg="black")
btn_check.pack(pady=10)

# Result label
label_result = tk.Label(root, text="", font=("Arial", 14, "bold"), bg="#e6f2ff")
label_result.pack(pady=15)

# Run the application
root.mainloop()
