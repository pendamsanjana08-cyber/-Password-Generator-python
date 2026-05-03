import tkinter as tk
from tkinter import messagebox
from generator import generate_password
from utils import validate_length
from utils import validate_length, check_strength

# ---------------- FUNCTION ---------------- #

def animate_text(text, index=0):
    if index <= len(text):
        result_var.set(text[:index])
        root.after(40, animate_text, text, index + 1)

def generate():
    try:
        length = int(entry_length.get())

        use_upper = var_upper.get()
        use_digits = var_digits.get()
        use_symbols = var_symbols.get()

        valid, message = validate_length(length, use_upper, use_digits, use_symbols)

        if not valid:
            messagebox.showerror("Error", message)
            return

        password = generate_password(length, use_upper, use_digits, use_symbols)

        animate_text(password)
        strength, color = check_strength(password)
        strength_label.config(text=f"Strength: {strength}", fg=color)

    except ValueError:
        messagebox.showerror("Error", "Enter a valid number")

def copy_password():
    root.clipboard_clear()
    root.clipboard_append(result_var.get())
    messagebox.showinfo("Copied", "Password copied!")

# ---------------- UI ---------------- #

root = tk.Tk()
root.title("Password Generator")
root.geometry("400x350")
root.config(bg="#1e1e2f", padx=20, pady=20)

strength_label = tk.Label(root,
                          text="Strength: ",
                          bg="#1e1e2f",
                          fg="white",
                          font=("Arial", 10, "bold"))
strength_label.pack(pady=5)

# Title
tk.Label(root, text="Password Generator",
         font=("Arial", 16, "bold"),
         bg="#1e1e2f", fg="white").pack(pady=10)

# Length
tk.Label(root, text="Password Length:",
         bg="#1e1e2f", fg="white").pack()

entry_length = tk.Entry(root, justify="center",
                        bg="#2c2c3c", fg="white",
                        insertbackground="white")
entry_length.pack(pady=5)

# Options
var_upper = tk.BooleanVar()
var_digits = tk.BooleanVar()
var_symbols = tk.BooleanVar()

tk.Checkbutton(root, text="Include Uppercase",
               variable=var_upper,
               bg="#1e1e2f", fg="white",
               selectcolor="#1e1e2f").pack()

tk.Checkbutton(root, text="Include Numbers",
               variable=var_digits,
               bg="#1e1e2f", fg="white",
               selectcolor="#1e1e2f").pack()

tk.Checkbutton(root, text="Include Symbols",
               variable=var_symbols,
               bg="#1e1e2f", fg="white",
               selectcolor="#1e1e2f").pack()

# Button
btn = tk.Button(root,
                text="Generate Password",
                bg="#4CAF50",
                fg="white",
                activebackground="#45a049",
                command=generate)
btn.pack(pady=10)

# Hover effect
def on_enter(e):
    e.widget.config(bg="#45a049")

def on_leave(e):
    e.widget.config(bg="#4CAF50")

btn.bind("<Enter>", on_enter)
btn.bind("<Leave>", on_leave)

# Result
result_var = tk.StringVar()

tk.Entry(root,
         textvariable=result_var,
         width=30,
         justify="center",
         bg="#2c2c3c",
         fg="#00ffcc").pack(pady=5)

# Copy Button
tk.Button(root,
          text="Copy Password",
          bg="#2196F3",
          fg="white",
          command=copy_password).pack(pady=5)

# Run
root.mainloop()