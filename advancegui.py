import tkinter as tk
from tkinter import ttk

window = tk.Tk()
window.title("Sam's Interest Calculator")
window.geometry("600x400")
window.resizable(False, False)

# =========================
# Currency Input
tk.Label(window, text="Currency Symbol:").grid(row=7, column=0, padx=10, pady=5, sticky="e")
currency_entry = tk.Entry(window)
currency_entry.grid(row=7, column=1, padx=10, pady=5)

currency_entry.insert(0, "₦")  # Default currency

def inputRow(text: str, value: str|int, row:int = 0, column:int = 0):
    # initialize frame
    container = tk.Frame(window, bd=2, relief="groove")
    container.grid(row=row, padx=5, pady=5)

    input = tk.Entry(container)
    label = tk.Label(container, text=text)

    label.grid(column=0, padx=10,pady=5)
    input.grid(row=0, column=column+1, padx=10,pady=5)
    input.insert(0, str(value))

    return container, input, label


# =========================
# Labels and Inputs
principal = inputRow("Principal", 0)
rate = inputRow("Rate (%)", 0, 1)
time = inputRow("Time (in years)", 0, 2)
sinterest = inputRow("Simple Interest", 0, 3)

# default remove siniterest
sinterest[0].grid_remove()

# Dropdown
tk.Label(window, text="Find:").grid(row=4, column=0, padx=10, pady=5, sticky="e")
dropdown = ttk.Combobox(window, values=["SI", "P", "R", "T"])
dropdown.grid(row=4, column=1, padx=10, pady=5)
dropdown.current(0)

def on_select_change(event: tk.Event[ttk.Combobox]):
    current_value = event.widget.get()
    interest = {
        "P": principal[0],
        "R": rate[0],
        "T": time[0],
        "SI": sinterest[0]
    }

    active_frame = interest[current_value]
    filtered = [(k,v) for k,v in interest.items() if k != current_value]

    if active_frame and active_frame.winfo_viewable():
        active_frame.grid_remove()
        
    for (_, frame) in filtered:
        frame.grid()

dropdown.bind("<<ComboboxSelected>>", on_select_change)

# =========================
# Label to show result
result_label = tk.Label(window, text="", justify="left")
result_label.grid(row=6, column=0, columnspan=2, padx=10, pady=5)

# =========================
# Functions
def calculate():
    try:
        principal_ = float(principal[1].get() or 0)
        rate_ = float(rate[1].get() or 0)
        time_ = float(time[1].get() or 0)
        sinterest_ = float(sinterest[1].get() or 0)
        choice = dropdown.get()
        currency = currency_entry.get()  # get the symbol from user

        if choice == "SI":
            si = principal_ * (rate_ / 100) * time_
            total = principal_ + si
            # Show results with commas and currency
            result_label.config(
                text=f"Principal: {currency}{principal_:,.2f}\n"
                     f"Rate: {rate_/100:.2f}%\n"
                     f"Time: {time_:.2f} years\n"
                     f"Simple Interest: {currency}{total:,.2f}"
            )
        elif choice == "R":
            r = sinterest_ / (principal_ * time_)
            total = r
            # Show results with commas and currency
            result_label.config(
                text=f"Principal: {currency}{principal_:,.2f}\n"
                     f"Time: {time_:.2f} years\n"
                     f"Simple Interest: {currency}{sinterest_:,.2f}\n"
                     f"Rate: {total:,.2f}%\n"
            )
        elif choice == "T":
            t = sinterest_ / (principal_ * (rate_ / 100))
            total = t  
            # Show results with commas and currency
            result_label.config(
                text=f"Principal: {currency}{principal_:,.2f}\n"
                     f"Rate: {rate_/100:.2f}%\n"
                     f"Simple Interest: {currency}{sinterest_:,.2f}\n"
                     f"Time: {total:,.2f} Years\n"
           )
        elif choice =="P":
            p = sinterest_ / ((rate_/100) * time_)
            total = p
            # Show results with commas and currency
            result_label.config(
               text=f"Rate: {rate_/100:.2f}%\n"
                    f"Time: {time_:.2f} years\n"
                    f"Simple Interest: {currency}{sinterest_:,.2f}\n"
                    f"Principal: {currency}{total:,.2f}\n" 
            )
        else:
            result_label.config(text="Calculation not implemented yet")
    except ValueError:
        result_label.config(text="Please enter valid numbers")

# =========================
# Button
calc_button = tk.Button(window, text="Calculate", command=calculate)
calc_button.grid(row=5, column=0, columnspan=2, pady=10)

window.mainloop()
