import tkinter as tk
from tkinter import ttk, messagebox
import main as tc  # Importing functions from main.py

def perform_conversion():
    try:
        temp = float(entry.get())
        conversion_type = conversion_var.get()

        if conversion_type == "Celsius to Fahrenheit":
            result = tc.celsius_to_fahrenheit(temp)
            output_label.config(text=f"Temperature in Fahrenheit: {result:.2f}")
        elif conversion_type == "Fahrenheit to Celsius":
            result = tc.fahrenheit_to_celsius(temp)
            output_label.config(text=f"Temperature in Celsius: {result:.2f}")
        elif conversion_type == "Celsius to Kelvin":
            result = tc.celsius_to_kelvin(temp)
            output_label.config(text=f"Temperature in Kelvin: {result:.2f}")
        elif conversion_type == "Kelvin to Celsius":
            result = tc.kelvin_to_celsius(temp)
            output_label.config(text=f"Temperature in Celsius: {result:.2f}")
        else:
            output_label.config(text="Please select a valid conversion type.")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a numeric value.")

# ---------------- GUI Setup ---------------- #
root = tk.Tk()
root.title("Task 1: Temperature Converter")

title_label = ttk.Label(root, text="Temperature Converter", font=("Helvetica", 16))
title_label.pack(pady=10)

entry = ttk.Entry(root, width=20)
entry.pack(pady=5)

conversion_var = tk.StringVar()
conversion_dropdown = ttk.Combobox(root, textvariable=conversion_var, state="readonly")
conversion_dropdown['values'] = (
    "Celsius to Fahrenheit",
    "Fahrenheit to Celsius",
    "Celsius to Kelvin",
    "Kelvin to Celsius"
)
conversion_dropdown.pack(pady=5)

convert_button = ttk.Button(root, text="Convert", command=perform_conversion)
convert_button.pack(pady=10)

output_label = ttk.Label(root, text="", font=("Helvetica", 12))
output_label.pack(pady=10)

root.mainloop()
