import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt



def linear_probing_insert(hash_size, data):
    hash_table = [None] * hash_size

    for value in data:
        hash_index = value % hash_size
        original_index = hash_index

        while hash_table[hash_index] is not None:
            hash_index = (hash_index + 1) % hash_size

            if hash_index == original_index:
                messagebox.showerror("Error", "Hash Table is Full!")
                return hash_table

        hash_table[hash_index] = value

    return hash_table



def insert_values():
    global final_table

    try:
        hash_size = int(size_entry.get())

        if hash_size <= 0:
            messagebox.showerror("Error", "Enter a valid hash table size!")
            return

        values = value_entry.get()

        if values.strip() == "":
            messagebox.showerror("Error", "Enter some values!")
            return

        data = list(map(int, values.split()))

        final_table = linear_probing_insert(hash_size, data)

        table_text.delete("1.0", tk.END)

        table_text.insert(tk.END, "FINAL HASH TABLE\n")
        table_text.insert(tk.END, "=================\n")

        for i, value in enumerate(final_table):
            table_text.insert(
                tk.END,
                f"Index {i} : {value}\n"
            )

    except ValueError:
        messagebox.showerror(
            "Error",
            "Please enter numbers only!"
        )



def plot_graph():
    if not final_table:
        messagebox.showerror(
            "Error",
            "First insert values!"
        )
        return

    graph_values = [
        0 if value is None else value
        for value in final_table
    ]

    indexes = list(range(len(final_table)))

    plt.figure(figsize=(8, 5))

    plt.bar(indexes, graph_values)

    plt.xlabel("Hash Table Index")
    plt.ylabel("Value")
    plt.title("Linear Probing Hash Table")

    plt.xticks(indexes)
    plt.grid(axis="y")

    plt.show()



def clear_all():
    size_entry.delete(0, tk.END)
    value_entry.delete(0, tk.END)
    table_text.delete("1.0", tk.END)



root = tk.Tk()
root.title("Linear Probing Hashing")
root.geometry("600x550")


title = tk.Label(
    root,
    text=" KRISH 085 LINEAR PROBING HASH TABLE",
    font=("Arial", 20, "bold")
)

title.pack(pady=20)


size_label = tk.Label(
    root,
    text="Enter Hash Table Size:",
    font=("Arial", 12)
)

size_label.pack()

size_entry = tk.Entry(
    root,
    font=("Arial", 14),
    width=30
)

size_entry.pack(pady=8)


value_label = tk.Label(
    root,
    text="Enter Values (space-separated):",
    font=("Arial", 12)
)

value_label.pack()

value_entry = tk.Entry(
    root,
    font=("Arial", 14),
    width=30
)

value_entry.pack(pady=8)


insert_button = tk.Button(
    root,
    text="INSERT VALUES",
    font=("Arial", 12, "bold"),
    command=insert_values,
    width=20
)

insert_button.pack(pady=10)


plot_button = tk.Button(
    root,
    text=" PLOT GRAPH",
    font=("Arial", 12, "bold"),
    command=plot_graph,
    width=20
)

plot_button.pack(pady=10)


clear_button = tk.Button(
    root,
    text="CLEAR",
    font=("Arial", 12),
    command=clear_all,
    width=20
)

clear_button.pack(pady=5)


table_text = tk.Text(
    root,
    height=12,
    width=40,
    font=("Courier New", 12)
)

table_text.pack(pady=15)


final_table = []


root.mainloop()
