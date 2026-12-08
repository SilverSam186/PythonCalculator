import tkinter as tk
from tkinter import ttk

window = tk.Tk()
window.title("CalcProject")
window.geometry("800x800")

tk.Label(window, text='Calculator').grid(row=0, column=0, padx=10, pady=5, sticky="e")
dropdown = ttk.Combobox(window, values=["Standard", "Interest", "Date", "Light", "Inches"])
dropdown.grid(row=0, column=1, padx=1, pady=5)
dropdown.current(0)


window.mainloop()
