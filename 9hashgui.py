import tkinter as tk
from tkinter import messagebox

size = 10
hash_table = [None] * size

def insert():
    try:
        key = int(key_entry.get())
        value = value_entry.get()

        index = key % size

        if hash_table[index] is None:
            hash_table[index] = (key, value)
            messagebox.showinfo("Success", "Value inserted successfully")
            display()
        else:
            messagebox.showerror("Error", "Collision occurred")

    except ValueError:
        messagebox.showerror("Error", "Enter a valid key")

def delete():
    try:
        key = int(key_entry.get())
        index = key % size

        if hash_table[index] is not None and hash_table[index][0] == key:
            hash_table[index] = None
            messagebox.showinfo("Success", "Value deleted successfully")
            display()
        else:
            messagebox.showerror("Error", "Key not found")

    except ValueError:
        messagebox.showerror("Error", "Enter a valid key")

def display():
    output.delete("1.0", tk.END)

    for i in range(size):
        if hash_table[i] is None:
            output.insert(tk.END, f"Index {i} : Empty\n")
        else:
            key, value = hash_table[i]
            output.insert(tk.END, f"Index {i} : {key} -> {value}\n")

def clear():
    key_entry.delete(0, tk.END)
    value_entry.delete(0, tk.END)

root = tk.Tk()
root.title("Hash Table")
root.geometry("500x500")

title = tk.Label(
    root,
    text="Hash Table",
    font=("Arial", 20, "bold")
)
title.pack(pady=20)

tk.Label(root, text="Enter Key").pack()
key_entry = tk.Entry(root)
key_entry.pack(pady=5)

tk.Label(root, text="Enter Value").pack()
value_entry = tk.Entry(root)
value_entry.pack(pady=5)

tk.Button(
    root,
    text="Insert",
    width=15,
    command=insert
).pack(pady=5)

tk.Button(
    root,
    text="Delete",
    width=15,
    command=delete
).pack(pady=5)

tk.Button(
    root,
    text="Traverse",
    width=15,
    command=display
).pack(pady=5)

tk.Button(
    root,
    text="Clear",
    width=15,
    command=clear
).pack(pady=5)

output = tk.Text(
    root,
    height=12,
    width=45
)
output.pack(pady=20)

root.mainloop()
