import tkinter as tk

# -------- Functions --------
def press(key):
    display.insert(tk.END, key)

def clear():
    display.delete(0, tk.END)

def calculate():
    try:
        result = eval(display.get())
        display.delete(0, tk.END)
        display.insert(0, str(result))
    except:
        display.delete(0, tk.END)
        display.insert(0, "Error")

# -------- Window --------
root = tk.Tk()
root.title("Calculator by DavlatDev15")
root.geometry("320x540")
root.resizable(False, False)
root.configure(bg="#1e1e1e")

# -------- Display --------
display = tk.Entry(
    root,
    font=("Segoe UI", 24),
    bg="#252526",
    fg="white",
    border=0,
    justify="right"
)
display.pack(fill="x", padx=15, pady=20, ipady=10)

# -------- Buttons --------
btn_frame = tk.Frame(root, bg="#1e1e1e")
btn_frame.pack()

buttons = [
    ("7", "#333333"), ("8", "#333333"), ("9", "#333333"), ("/", "#ff9500"),
    ("4", "#333333"), ("5", "#333333"), ("6", "#333333"), ("*", "#ff9500"),
    ("1", "#333333"), ("2", "#333333"), ("3", "#333333"), ("-", "#ff9500"),
    ("0", "#333333"), (".", "#333333"), ("=", "#4caf50"), ("+", "#ff9500")
]

row = 0
col = 0

for text, color in buttons:
    if text == "=":
        btn = tk.Button(
            btn_frame, text=text, bg=color, fg="white",
            font=("Segoe UI", 16), width=5, height=2,
            border=0, command=calculate
        )
    else:
        btn = tk.Button(
            btn_frame, text=text, bg=color, fg="white",
            font=("Segoe UI", 16), width=5, height=2,
            border=0, command=lambda t=text: press(t)
        )

    btn.grid(row=row, column=col, padx=5, pady=5)
    col += 1
    if col == 4:
        col = 0
        row += 1

# -------- Clear Button --------
clear_btn = tk.Button(
    root, text="CLEAR", bg="#d32f2f", fg="white",
    font=("Segoe UI", 14), border=0, command=clear
)
clear_btn.pack(fill="x", padx=15, pady=10)

root.mainloop()
