import tkinter as tk
from tkinter import messagebox
from datetime import date

def calculate_age():
    try:
        d = int(day_entry.get())
        m = int(month_entry.get())
        y = int(year_entry.get())

        dob = date(y, m, d)
        today = date.today()

        # Calculate age
        age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))

        result_label.config(text=f"Your Age: {age} years")

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid date values.")

# Main window
root = tk.Tk()
root.title("Age Calculator")
root.geometry("300x250")

# Labels and Entries
tk.Label(root, text="Enter Date of Birth", font=("Arial", 12, "bold")).pack(pady=10)

tk.Label(root, text="Day:").pack()
day_entry = tk.Entry(root)
day_entry.pack()

tk.Label(root, text="Month:").pack()
month_entry = tk.Entry(root)
month_entry.pack()

tk.Label(root, text="Year:").pack()
year_entry = tk.Entry(root)
year_entry.pack()

# Calculate button
tk.Button(root, text="Calculate Age", command=calculate_age).pack(pady=10)

# Result label
result_label = tk.Label(root, text="Your Age: ", font=("Arial", 12))
result_label.pack()

root.mainloop()
