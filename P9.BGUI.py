import tkinter as tk
from tkinter import messagebox
from collections import deque, defaultdict
import matplotlib.pyplot as plt
import networkx as nx


class Graph:

    def __init__(self):
        self.graph = defaultdict(list)

    def add_vertex(self, vertex):
        if vertex not in self.graph:
            self.graph[vertex] = []

    def add_edge(self, vertex1, vertex2):
        if vertex1 in self.graph and vertex2 in self.graph:
            self.graph[vertex1].append(vertex2)
            self.graph[vertex2].append(vertex1)

    def bfs_tree(self, start):
        visited = set()
        bfs_tree = defaultdict(list)

        queue = deque([start])
        visited.add(start)

        while queue:
            current = queue.popleft()

            for neighbor in self.graph[current]:

                if neighbor not in visited:
                    visited.add(neighbor)
                    bfs_tree[current].append(neighbor)
                    queue.append(neighbor)

        return bfs_tree



graph = Graph()
bfs_result = {}


def add_vertices():

    vertices = vertex_entry.get().split()

    if not vertices:
        messagebox.showerror("Error", "Enter vertices!")
        return

    graph.graph.clear()

    for vertex in vertices:
        graph.add_vertex(vertex)

    output.delete("1.0", tk.END)

    output.insert(tk.END, "Vertices Added:\n")
    output.insert(tk.END, ", ".join(vertices))


def add_edges():

    edge_text = edge_entry.get()

    if not edge_text:
        messagebox.showerror("Error", "Enter edges!")
        return

    edges = edge_text.split(",")

    for edge in edges:

        vertices = edge.strip().split()

        if len(vertices) != 2:
            messagebox.showerror(
                "Error",
                "Enter edges like: A-B, A-C, B-D"
            )
            return

        v1 = vertices[0]
        v2 = vertices[1]

        if v1 not in graph.graph or v2 not in graph.graph:
            messagebox.showerror(
                "Error",
                f"Vertex {v1} or {v2} does not exist!"
            )
            return

        graph.add_edge(v1, v2)

    output.delete("1.0", tk.END)

    output.insert(tk.END, "Edges Added Successfully!\n\n")

    for vertex, edges in graph.graph.items():
        output.insert(
            tk.END,
            f"{vertex} : {edges}\n"
        )


def run_bfs():

    global bfs_result

    start = start_entry.get().strip()

    if start not in graph.graph:
        messagebox.showerror(
            "Error",
            "Starting vertex does not exist!"
        )
        return

    bfs_result = graph.bfs_tree(start)

    output.delete("1.0", tk.END)

    output.insert(
        tk.END,
        f"BREADTH FIRST SEARCH\n"
        f"Starting Vertex: {start}\n"
        f"============================\n\n"
    )

    output.insert(tk.END, "BFS Tree:\n")

    for vertex, children in bfs_result.items():
        output.insert(
            tk.END,
            f"{vertex} -> {children}\n"
        )

    visited = set()
    queue = deque([start])
    order = []

    visited.add(start)

    while queue:

        current = queue.popleft()
        order.append(current)

        for neighbor in graph.graph[current]:

            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    output.insert(
        tk.END,
        "\nBFS Traversal:\n"
    )

    output.insert(
        tk.END,
        " -> ".join(order)
    )


def plot_graph():

    if not graph.graph:
        messagebox.showerror(
            "Error",
            "First add vertices and edges!"
        )
        return

    G = nx.Graph()

    for vertex in graph.graph:
        G.add_node(vertex)

    for vertex in graph.graph:

        for neighbor in graph.graph[vertex]:

            G.add_edge(vertex, neighbor)

    plt.figure(figsize=(8, 6))

    pos = nx.spring_layout(G, seed=10)

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_size=2000,
        font_size=14,
        font_weight="bold"
    )

    plt.title("Graph")
    plt.show()


def plot_bfs_tree():

    if not bfs_result:
        messagebox.showerror(
            "Error",
            "First run BFS!"
        )
        return

    G = nx.DiGraph()

    for parent, children in bfs_result.items():

        for child in children:
            G.add_edge(parent, child)

    plt.figure(figsize=(8, 6))

    pos = nx.spring_layout(G, seed=10)

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_size=2000,
        font_size=14,
        font_weight="bold",
        arrows=True
    )

    plt.title("Breadth-First Search Tree")

    plt.show()


def clear_all():

    vertex_entry.delete(0, tk.END)
    edge_entry.delete(0, tk.END)
    start_entry.delete(0, tk.END)

    output.delete("1.0", tk.END)

    graph.graph.clear()

    global bfs_result
    bfs_result = {}



root = tk.Tk()

root.title("BFS Graph GUI")

root.geometry("700x700")



title = tk.Label(
    root,
    text="BREADTH-FIRST SEARCH",
    font=("Arial", 22, "bold")
)

title.pack(pady=15)



tk.Label(
    root,
    text="Enter Vertices:",
    font=("Arial", 13)
).pack()

vertex_entry = tk.Entry(
    root,
    width=50,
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
    width=50,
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
    font=("Arial", 13)
)

start_entry.pack(pady=5)


tk.Button(
    root,
    text="RUN BFS",
    width=20,
    font=("Arial", 12, "bold"),
    command=run_bfs
).pack(pady=10)



tk.Button(
    root,
    text="PLOT GRAPH",
    width=20,
    font=("Arial", 12, "bold"),
    command=plot_graph
).pack(pady=5)


tk.Button(
    root,
    text="PLOT BFS TREE",
    width=20,
    font=("Arial", 12, "bold"),
    command=plot_bfs_tree
).pack(pady=5)



output = tk.Text(
    root,
    height=12,
    width=60,
    font=("Courier New", 11)
)

output.pack(pady=15)



tk.Button(
    root,
    text="CLEAR",
    width=20,
    command=clear_all
).pack(pady=5)


root.mainloop()
