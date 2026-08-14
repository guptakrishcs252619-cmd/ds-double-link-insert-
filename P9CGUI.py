import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
import networkx as nx
from collections import defaultdict



class Graph:

    def __init__(self):
        self.graph = defaultdict(list)

    def add_vertex(self, vertex):
        if vertex not in self.graph:
            self.graph[vertex] = []

    def add_edge(self, vertex1, vertex2):
        if vertex1 in self.graph and vertex2 in self.graph:

            if vertex2 not in self.graph[vertex1]:
                self.graph[vertex1].append(vertex2)

            if vertex1 not in self.graph[vertex2]:
                self.graph[vertex2].append(vertex1)

    def dfs_tree(self, start):

        visited = set()
        dfs_tree = defaultdict(list)
        dfs_order = []

        def dfs(v):

            visited.add(v)
            dfs_order.append(v)

            for neighbor in self.graph[v]:

                if neighbor not in visited:

                    dfs_tree[v].append(neighbor)

                    dfs(neighbor)

        dfs(start)

        return dfs_tree, dfs_order



g = Graph()
current_dfs_tree = {}



def add_vertices():

    global g

    vertices = vertex_entry.get().upper().split()

    if not vertices:
        messagebox.showerror(
            "Error",
            "Enter vertices!"
        )
        return

    g = Graph()

    for vertex in vertices:
        g.add_vertex(vertex)

    output.delete("1.0", tk.END)

    output.insert(
        tk.END,
        "Vertices Added Successfully!\n\n"
    )

    output.insert(
        tk.END,
        "Vertices: " + " ".join(vertices)
    )



def add_edges():

    if not g.graph:
        messagebox.showerror(
            "Error",
            "First add vertices!"
        )
        return

    edge_text = edge_entry.get().upper()

    if not edge_text:
        messagebox.showerror(
            "Error",
            "Enter edges!"
        )
        return

    for vertex in g.graph:
        g.graph[vertex] = []

    edges = edge_text.split(",")

    for edge in edges:

        parts = edge.strip().split()

        if len(parts) != 2:

            messagebox.showerror(
                "Error",
                "Use format:\nA B, A C, B D, B E"
            )
            return

        v1 = parts[0]
        v2 = parts[1]

        if v1 not in g.graph or v2 not in g.graph:

            messagebox.showerror(
                "Error",
                "Vertex does not exist!"
            )
            return

        g.add_edge(v1, v2)

    output.delete("1.0", tk.END)

    output.insert(
        tk.END,
        "Graph Created Successfully!\n\n"
    )

    for vertex in g.graph:

        output.insert(
            tk.END,
            f"{vertex}: {g.graph[vertex]}\n"
        )




def run_dfs():

    global current_dfs_tree

    if not g.graph:

        messagebox.showerror(
            "Error",
            "First add vertices and edges!"
        )
        return

    start = start_entry.get().upper().strip()

    if start not in g.graph:

        messagebox.showerror(
            "Error",
            "Starting vertex does not exist!"
        )
        return

    current_dfs_tree, dfs_order = g.dfs_tree(start)

    output.delete("1.0", tk.END)

    output.insert(
        tk.END,
        "DEPTH-FIRST SEARCH\n"
    )

    output.insert(
        tk.END,
        "============================\n\n"
    )

    output.insert(
        tk.END,
        f"Starting Vertex: {start}\n\n"
    )

    output.insert(
        tk.END,
        "DFS Traversal:\n\n"
    )

    output.insert(
        tk.END,
        " -> ".join(dfs_order)
    )

    output.insert(
        tk.END,
        "\n\nDFS Tree:\n\n"
    )

    for parent, children in current_dfs_tree.items():

        output.insert(
            tk.END,
            f"{parent} -> {', '.join(children)}\n"
        )



def tree_position(tree, root):

    levels = {}

    def find_levels(node, level):

        if level not in levels:
            levels[level] = []

        levels[level].append(node)

        for child in tree.get(node, []):
            find_levels(child, level + 1)

    find_levels(root, 0)

    pos = {}

    for level, nodes in levels.items():

        count = len(nodes)

        for i, node in enumerate(nodes):

            x = (i - (count - 1) / 2) * 2.5
            y = -level * 2.0

            pos[node] = (x, y)

    return pos



def plot_graph():

    if not g.graph:

        messagebox.showerror(
            "Error",
            "First create the graph!"
        )
        return

    G = nx.Graph()

    for vertex in g.graph:
        G.add_node(vertex)

    for vertex in g.graph:

        for neighbor in g.graph[vertex]:

            G.add_edge(vertex, neighbor)

    plt.figure(figsize=(9, 7))

    start = start_entry.get().upper().strip()

    if start in g.graph:

        temp_tree = defaultdict(list)

        visited = set()
        queue = [start]

        visited.add(start)

        while queue:

            current = queue.pop(0)

            for neighbor in g.graph[current]:

                if neighbor not in visited:

                    visited.add(neighbor)

                    temp_tree[current].append(neighbor)

                    queue.append(neighbor)

        pos = tree_position(temp_tree, start)

    else:

        pos = nx.spring_layout(
            G,
            seed=10
        )

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_size=2000,
        font_size=16,
        font_weight="bold",
        arrows=False
    )

    plt.title(
        "Original Graph",
        fontsize=18,
        fontweight="bold"
    )

    plt.axis("off")

    plt.show()



def plot_dfs_tree():

    if not current_dfs_tree:

        messagebox.showerror(
            "Error",
            "First run DFS!"
        )
        return

    start = start_entry.get().upper().strip()

    T = nx.Graph()

    for parent in current_dfs_tree:

        for child in current_dfs_tree[parent]:

            T.add_edge(parent, child)

    pos = tree_position(
        current_dfs_tree,
        start
    )

    plt.figure(figsize=(9, 7))

    nx.draw(
        T,
        pos,
        with_labels=True,
        node_size=2200,
        font_size=17,
        font_weight="bold",
        arrows=False
    )

    plt.title(
        "Depth-First Search Tree",
        fontsize=18,
        fontweight="bold"
    )

    plt.axis("off")

    plt.show()



def clear_all():

    global g
    global current_dfs_tree

    vertex_entry.delete(0, tk.END)
    edge_entry.delete(0, tk.END)
    start_entry.delete(0, tk.END)

    output.delete("1.0", tk.END)

    g = Graph()
    current_dfs_tree = {}



root = tk.Tk()

root.title("DFS Graph GUI")

root.geometry("700x720")


tk.Label(
    root,
    text="DEPTH-FIRST SEARCH",
    font=("Arial", 22, "bold")
).pack(pady=20)




tk.Label(
    root,
    text="Enter Vertices:",
    font=("Arial", 13)
).pack()

vertex_entry = tk.Entry(
    root,
    width=55,
    font=("Arial", 13)
)

vertex_entry.pack(pady=5)

tk.Label(
    root,
    text="Example: A B C D E F",
    font=("Arial", 10)
).pack()

tk.Button(
    root,
    text="ADD VERTICES",
    width=20,
    command=add_vertices
).pack(pady=8)




tk.Label(
    root,
    text="Enter Edges:",
    font=("Arial", 13)
).pack()

edge_entry = tk.Entry(
    root,
    width=55,
    font=("Arial", 13)
)

edge_entry.pack(pady=5)

tk.Label(
    root,
    text="Example: A B, A C, B D, B E, C F",
    font=("Arial", 10)
).pack()

tk.Button(
    root,
    text="ADD EDGES",
    width=20,
    command=add_edges
).pack(pady=8)




tk.Label(
    root,
    text="Starting Vertex:",
    font=("Arial", 13)
).pack()

start_entry = tk.Entry(
    root,
    width=20,
    font=("Arial", 13),
    justify="center"
)

start_entry.pack(pady=5)



tk.Button(
    root,
    text="RUN DFS",
    width=25,
    font=("Arial", 12, "bold"),
    command=run_dfs
).pack(pady=10)

tk.Button(
    root,
    text="PLOT GRAPH",
    width=25,
    font=("Arial", 12, "bold"),
    command=plot_graph
).pack(pady=5)

tk.Button(
    root,
    text="PLOT DFS TREE",
    width=25,
    font=("Arial", 12, "bold"),
    command=plot_dfs_tree
).pack(pady=5)




output = tk.Text(
    root,
    width=60,
    height=10,
    font=("Courier New", 11)
)

output.pack(pady=15)



tk.Button(
    root,
    text="CLEAR",
    width=25,
    command=clear_all
).pack(pady=5)



root.mainloop()
