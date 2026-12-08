import tkinter as tk

# Colors
bg = "#2b2b2b"
btn = "#444444"
txt = "white"
entry_bg = "#1e1e1e"

window = tk.Tk()
window.title("Yards & Inches Converter")
window.geometry("350x300")
window.configure(bg=bg)

def yards_to_inches():
    try:
        yards = float(entry.get())
        result.set(f"{yards * 36:.2f} inches")
    except:
        result.set("Error")

def inches_to_yards():
    try:
        inches = float(entry.get())
        result.set(f"{inches / 36:.2f} yards")
    except:
        result.set("Error")

tk.Label(window,text="Enter Value",bg=bg,fg=txt,font=("Arial",14)).pack(pady=10)

entry = tk.Entry(window,font=("Arial",14),bg=entry_bg,fg=txt)
entry.pack(pady=10)

tk.Button(window,text="Yards → Inches",bg=btn,fg=txt,
          command=yards_to_inches).pack(pady=5)

tk.Button(window,text="Inches → Yards",bg=btn,fg=txt,
          command=inches_to_yards).pack(pady=5)

result = tk.StringVar()
tk.Label(window,textvariable=result,bg=bg,fg=txt,font=("Arial",16)).pack(pady=20)

window.mainloop()