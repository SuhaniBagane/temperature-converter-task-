import tkinter as tk
from tkinter import ttk, messagebox
import random
import main as tc  # import our backend functions from main.py

# ---------------- Fun facts ---------------- #
FUN_FACTS = [
    "Absolute zero is −273.15°C — the coldest possible temperature.",
    "Water boils at 100°C (212°F) at sea level.",
    "Celsius and Fahrenheit are equal at −40°.",
    "The Sun’s surface is ~5,500°C.",
    "Room temperature is typically ~20–25°C.",
    "Kelvin scale starts at absolute zero; no negative Kelvin.",
    "A fever is usually considered above 38°C (100.4°F).",
    "Liquid nitrogen boils at −196°C.",
    "The hottest air temperature recorded on Earth: 56.7°C (Death Valley, 1913).",
    "Your body temperature is ~37°C (98.6°F)."
]

# ---------------- Helpers for theme & thermometer ---------------- #
def classify_celsius(c: float) -> str:
    """Return 'cold', 'warm' or 'hot' based on Celsius."""
    if c <= 15:
        return "cold"
    elif c <= 30:
        return "warm"
    else:
        return "hot"

def palette(kind: str):
    """Return (bg_hex, accent_hex) for theme & thermometer color."""
    if kind == "cold":
        return ("#E3F2FD", "#2196F3")  # light blue bg, blue accent
    if kind == "warm":
        return ("#FFF3E0", "#FB8C00")  # light orange bg, orange accent
    return ("#FFEBEE", "#E53935")      # light red bg, red accent

def clamp(v, lo, hi):
    return max(lo, min(hi, v))

# ---------------- GUI app ---------------- #
class TempApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Task 1: Temperature Converter")
        self.geometry("560x380")
        self.minsize(560, 380)

        # container to recolor easily
        self.bg_frame = tk.Frame(self, bg="#F7F7F7")
        self.bg_frame.pack(fill="both", expand=True)

        # Title
        self.title_label = tk.Label(
            self.bg_frame, text="Temperature Converter",
            font=("Segoe UI", 18, "bold"), bg=self.bg_frame["bg"]
        )
        self.title_label.pack(pady=(14, 6))

        # Input row
        row = tk.Frame(self.bg_frame, bg=self.bg_frame["bg"])
        row.pack(pady=6)

        tk.Label(row, text="Enter value:", font=("Segoe UI", 12), bg=row["bg"]).grid(row=0, column=0, padx=6, pady=4, sticky="e")
        self.entry = tk.Entry(row, font=("Segoe UI", 12), width=16)
        self.entry.grid(row=0, column=1, padx=6, pady=4)

        tk.Label(row, text="Convert:", font=("Segoe UI", 12), bg=row["bg"]).grid(row=0, column=2, padx=(16,6), pady=4, sticky="e")
        self.conversion_var = tk.StringVar(value="Celsius to Fahrenheit")
        self.combo = ttk.Combobox(
            row, textvariable=self.conversion_var, state="readonly", width=28,
            values=(
                "Celsius to Fahrenheit",
                "Fahrenheit to Celsius",
                "Celsius to Kelvin",
                "Kelvin to Celsius"
            )
        )
        self.combo.grid(row=0, column=3, padx=6, pady=4)

        # Buttons
        btns = tk.Frame(self.bg_frame, bg=self.bg_frame["bg"])
        btns.pack(pady=4)
        self.convert_btn = tk.Button(btns, text="Convert", font=("Segoe UI", 11, "bold"),
                                     command=self.perform_conversion, cursor="hand2")
        self.convert_btn.grid(row=0, column=0, padx=6, pady=6)

        self.clear_btn = tk.Button(btns, text="Clear", font=("Segoe UI", 11),
                                   command=self.clear_all, cursor="hand2")
        self.clear_btn.grid(row=0, column=1, padx=6, pady=6)

        # Result
        self.result_label = tk.Label(self.bg_frame, text="Result will appear here.",
                                     font=("Segoe UI", 13), bg=self.bg_frame["bg"])
        self.result_label.pack(pady=(2, 10))

        # Layout: left = thermometer canvas, right = fact box
        mid = tk.Frame(self.bg_frame, bg=self.bg_frame["bg"])
        mid.pack(fill="x", expand=True, pady=4)

        # Thermometer canvas
        self.canvas = tk.Canvas(mid, width=110, height=240, bg=self.bg_frame["bg"], highlightthickness=0)
        self.canvas.pack(side="left", padx=24)

        # Draw thermometer outline
        # Tube
        self.canvas.create_rectangle(52, 20, 58, 170, outline="#333333", width=2)
        # Bulb
        self.canvas.create_oval(38, 160, 72, 194, outline="#333333", width=2)

        # Mercury (dynamic parts): tube fill and bulb fill
        self.mercury_tube = self.canvas.create_rectangle(54, 170, 56, 170, outline="", fill="#2196F3")
        self.mercury_bulb = self.canvas.create_oval(40, 162, 70, 192, outline="", fill="#2196F3")

        # Fun fact box
        right = tk.Frame(mid, bg=self.bg_frame["bg"])
        right.pack(side="left", fill="both", expand=True, padx=(10, 16))

        tk.Label(right, text="Fun Fact / Thought of the Day",
                 font=("Segoe UI", 12, "bold"), bg=right["bg"]).pack(anchor="w", pady=(2, 6))
        self.fact_label = tk.Label(right, text=self.random_fact(), wraplength=360,
                                   justify="left", font=("Segoe UI", 11), bg=right["bg"])
        self.fact_label.pack(anchor="w")

        # Apply initial theme (warm-mid)
        self.apply_theme_for_celsius(25.0)

    # ---------------- Logic ---------------- #
    def random_fact(self):
        return random.choice(FUN_FACTS)

    def clear_all(self):
        self.entry.delete(0, tk.END)
        self.result_label.config(text="Result will appear here.")
        self.fact_label.config(text=self.random_fact())
        self.apply_theme_for_celsius(25.0)  # reset to neutral

    def perform_conversion(self):
        raw = self.entry.get().strip()
        if not raw:
            messagebox.showwarning("Input needed", "Please enter a temperature value.")
            return

        try:
            val = float(raw)
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a numeric value.")
            return

        choice = self.conversion_var.get()
        # Validate physical bounds for Kelvin
        if choice == "Kelvin to Celsius" and val < 0:
            messagebox.showerror("Invalid Kelvin", "Kelvin cannot be negative.")
            return
        if choice == "Celsius to Kelvin" and val < -273.15:
            messagebox.showerror("Invalid Celsius", "Below −273.15°C is not physically possible.")
            return

        # Compute result & pick a Celsius value for theming/thermometer
        if choice == "Celsius to Fahrenheit":
            result = tc.celsius_to_fahrenheit(val)
            self.result_label.config(text=f"{val:.2f} °C = {result:.2f} °F")
            celsius_for_theme = val
        elif choice == "Fahrenheit to Celsius":
            result = tc.fahrenheit_to_celsius(val)
            self.result_label.config(text=f"{val:.2f} °F = {result:.2f} °C")
            celsius_for_theme = result
        elif choice == "Celsius to Kelvin":
            result = tc.celsius_to_kelvin(val)
            self.result_label.config(text=f"{val:.2f} °C = {result:.2f} K")
            celsius_for_theme = val
        else:  # Kelvin to Celsius
            result = tc.kelvin_to_celsius(val)
            self.result_label.config(text=f"{val:.2f} K = {result:.2f} °C")
            celsius_for_theme = result

        # Update fun fact & theme
        self.fact_label.config(text=self.random_fact())
        self.apply_theme_for_celsius(celsius_for_theme)

    # ---------------- Theme & thermometer ---------------- #
    def apply_theme_for_celsius(self, celsius_value: float):
        kind = classify_celsius(celsius_value)
        bg, accent = palette(kind)

        # Background theme
        self.bg_frame.configure(bg=bg)
        for w in self.bg_frame.winfo_children():
            self._apply_bg_recursive(w, bg)

        # Canvas background
        self.canvas.configure(bg=bg)

        # Thermometer mercury color & height
        self.canvas.itemconfig(self.mercury_tube, fill=accent)
        self.canvas.itemconfig(self.mercury_bulb, fill=accent)

        # Map Celsius (−50 to 100) to tube height (y: 170 down to 20)
        c = clamp(celsius_value, -50.0, 100.0)
        y_bottom = 170
        y_top = 20
        t = (c - (-50.0)) / (100.0 - (-50.0))  # 0..1
        y_fill_top = y_bottom - t * (y_bottom - y_top)

        # Update mercury tube fill (x1, y1, x2, y2)
        self.canvas.coords(self.mercury_tube, 54, y_fill_top, 56, y_bottom)

    def _apply_bg_recursive(self, widget, color):
        # Set bg on tk widgets
        try:
            widget.configure(bg=color)
        except tk.TclError:
            pass
        # Recurse
        for child in widget.winfo_children():
            self._apply_bg_recursive(child, color)

if __name__ == "__main__":
    app = TempApp()
    app.mainloop()
