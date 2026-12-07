
import tkinter as tk

root = tk.Tk()
root.geometry("600x250")
root.configure(bg="#F3F5F6")

# Display container
display = tk.Frame(
    root,
    bg="#E9EEF0",
    padx=25,
    pady=20,
    highlightbackground="#FFFFFF",
    highlightthickness=2
)
display.pack(fill="both", padx=20, pady=20, expand=True)


# Right side
right = tk.Frame(display, bg="#E9EEF0")
right.pack(side="right", anchor="e")

# Expression Entry
expression_entry = tk.Entry(
    right,
    font=("Arial", 22),
    bg="#E9EEF0",
    fg="#555D63",
    justify="right",
    relief="flat",
    bd=0,
    insertbackground="#204B39"
)

# Result
result = tk.Label(
    right,
    text="5",
    font=("Arial", 42, "bold"),
    bg="#E9EEF0",
    fg="#17252B"
)
result.pack(anchor="e")

root.mainloop()
