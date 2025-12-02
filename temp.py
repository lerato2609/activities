import tkinter as tk
from tkinter import messagebox

def c_to_f():
    try:
        c = float(entry.get())
        f = c * 9/5 + 32
        result_label.config(text=f"{c}°C = {f:.2f}°F")
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number.")

def f_to_c():
    try:
        f = float(entry.get())
        c = (f - 32) * 5/9
        result_label.config(text=f"{f}°F = {c:.2f}°C")
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number.")

# Create main window
root = tk.Tk()
root.title("Temperature Converter")
root.geometry("300x150")

# Input field
entry = tk.Entry(root, width=20)
entry.pack(pady=10)

# Buttons
btn_c_to_f = tk.Button(root, text="Celsius → Fahrenheit", command=c_to_f)
btn_c_to_f.pack(pady=5)

btn_f_to_c = tk.Button(root, text="Fahrenheit → Celsius", command=f_to_c)
btn_f_to_c.pack(pady=5)

# Result label
result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=10)

# Run the app
root.mainloop()