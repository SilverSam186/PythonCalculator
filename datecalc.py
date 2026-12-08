import tkinter as tk
from tkinter import messagebox
from datetime import datetime, timedelta

# =========================
# Colors
bg_color = "#2b2b2b"
button_color = "#444444"
hover_color = "#555555"
text_color = "white"
entry_color = "#1e1e1e"

# =========================
# Window
window = tk.Tk()
window.title("Time / Date Calculator")
window.geometry("450x450")
window.configure(bg=bg_color)
window.resizable(False, False)

# =========================
# Functions

def days_between():

    try:
        date1 = datetime.strptime(entry1.get(), "%d/%m/%Y")
        date2 = datetime.strptime(entry2.get(), "%d/%m/%Y")

        difference = abs((date2 - date1).days)

        result_label.config(
            text=f"Days Between: {difference}"
        )

    except:
        messagebox.showerror(
            "Error",
            "Use DD/MM/YYYY format"
        )

def add_days():

    try:
        date = datetime.strptime(entry1.get(), "%d/%m/%Y")
        days = int(entry_days.get())

        new_date = date + timedelta(days=days)

        result_label.config(
            text=f"New Date: {new_date.strftime('%d/%m/%Y')}"
        )

    except:
        messagebox.showerror(
            "Error",
            "Invalid input"
        )

def show_today():

    today = datetime.now()

    result_label.config(
        text=today.strftime(
            "Today:\n%A, %d %B %Y"
        )
    )

# =========================
# Labels

tk.Label(window,
         text="Date 1 (DD/MM/YYYY)",
         bg=bg_color,
         fg=text_color,
         font=("Arial",12)
).pack(pady=5)

entry1 = tk.Entry(window,
                  font=("Arial",14),
                  bg=entry_color,
                  fg=text_color)

entry1.pack(pady=5)

tk.Label(window,
         text="Date 2 (DD/MM/YYYY)",
         bg=bg_color,
         fg=text_color,
         font=("Arial",12)
).pack(pady=5)

entry2 = tk.Entry(window,
                  font=("Arial",14),
                  bg=entry_color,
                  fg=text_color)

entry2.pack(pady=5)

tk.Label(window,
         text="Days to Add",
         bg=bg_color,
         fg=text_color,
         font=("Arial",12)
).pack(pady=5)

entry_days = tk.Entry(window,
                      font=("Arial",14),
                      bg=entry_color,
                      fg=text_color)

entry_days.pack(pady=5)

# =========================
# Buttons

tk.Button(window,
          text="Days Between",
          font=("Arial",12),
          bg=button_color,
          fg=text_color,
          activebackground=hover_color,
          command=days_between
).pack(pady=5)

tk.Button(window,
          text="Add Days",
          font=("Arial",12),
          bg=button_color,
          fg=text_color,
          activebackground=hover_color,
          command=add_days
).pack(pady=5)

tk.Button(window,
          text="Show Today",
          font=("Arial",12),
          bg=button_color,
          fg=text_color,
          activebackground=hover_color,
          command=show_today
).pack(pady=5)

# =========================
# Result

result_label = tk.Label(window,
                        text="Result",
                        bg=bg_color,
                        fg=text_color,
                        font=("Arial",14))

result_label.pack(pady=20)

# =========================
window.mainloop()