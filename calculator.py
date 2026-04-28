import tkinter as tk

# Create window
root = tk.Tk()
root.title("Calculator")
root.geometry("320x450")
root.resizable(False, False)
root.configure(bg="#202124")  # dark theme like Google

# Display
entry = tk.Entry(root, font=("Arial", 24), bd=0, bg="#202124", fg="white", justify="right")
entry.pack(fill="both", ipadx=8, ipady=20, padx=10, pady=10)

# Button click function
def click(value):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + str(value))

# Clear screen
def clear():
    entry.delete(0, tk.END)

# Calculate result
def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Button layout
buttons = [
    ["C", "(", ")", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "="]
]

# Button frame
frame = tk.Frame(root, bg="#202124")
frame.pack()

# Create buttons
for row in buttons:
    row_frame = tk.Frame(frame, bg="#202124")
    row_frame.pack(expand=True, fill="both")

    for btn in row:
        if btn == "=":
            action = calculate
        elif btn == "C":
            action = clear
        else:
            action = lambda x=btn: click(x)

        tk.Button(
            row_frame,
            text=btn,
            font=("Arial", 16),
            bg="#303134",
            fg="white",
            bd=0,
            command=action
        ).pack(side="left", expand=True, fill="both", padx=5, pady=5)

# Run app
root.mainloop()