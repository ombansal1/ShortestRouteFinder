import heapq

class Graph:
    def __init__(self):
        # adjacency: { node: {neighbor: weight, ...}, ... }
        self.adj = {}

    # ---------- Core Graph Ops ----------
    def add_node(self, n):
        n = n.strip()
        if not n or n in self.adj:
            return False
        self.adj[n] = {}
        return True

    def delete_node(self, n):
        if n not in self.adj:
            return False
        # remove incoming edges
        for u in self.adj:
            self.adj[u].pop(n, None)
        # remove node
        self.adj.pop(n, None)
        return True

    def add_edge(self, u, v, w, directed=True):
        if u not in self.adj or v not in self.adj or w < 0:
            return False
        self.adj[u][v] = float(w)
        if not directed:
            self.adj[v][u] = float(w)
        return True

    def delete_edge(self, u, v, directed=True):
        if u not in self.adj or v not in self.adj:
            return False
        changed = v in self.adj[u]
        self.adj[u].pop(v, None)
        if not directed:
            self.adj[v].pop(u, None)
        return changed

    def show(self):
        if not self.adj:
            print("Graph is empty.")
            return
        print("Graph (Adjacency List):")
        for u in sorted(self.adj):
            edges = ", ".join(f"{u}->{v}({w})" for v, w in self.adj[u].items())
            print(f"  {u}: {edges if edges else '∅'}")

    # ---------- Dijkstra ----------
    def dijkstra(self, src, dst=None):
        if src not in self.adj:
            raise ValueError(f"Source '{src}' not found.")
        dist = {n: float('inf') for n in self.adj}
        prev = {n: None for n in self.adj}
        dist[src] = 0.0

        pq = [(0.0, src)]
        visited = set()

        while pq:
            d, u = heapq.heappop(pq)
            if u in visited:
                continue
            visited.add(u)

            if dst is not None and u == dst:
                break

            for v, w in self.adj[u].items():
                if v in visited:
                    continue
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    prev[v] = u
                    heapq.heappush(pq, (nd, v))
        return dist, prev

    def path(self, prev, src, dst):
        if src not in prev or dst not in prev:
            return []
        cur, out = dst, []
        while cur is not None:
            out.append(cur)
            if cur == src:
                break
            cur = prev[cur]
        out.reverse()
        return out if out and out[0] == src else []

# ---------- Sample Graph (Maharashtra 10-city) ----------
def load_sample_graph(g):
    cities = [
        "Mumbai", "Pune", "Nashik", "Chhatrapati Sambhajinagar",
        "Jalgaon", "Nagpur", "Amravati", "Kolhapur", "Solapur", "Nanded"
    ]
    for c in cities:
        g.add_node(c)

    edges = [
        ("Mumbai", "Pune", 150),
        ("Mumbai", "Nashik", 170),
        ("Mumbai", "Chhatrapati Sambhajinagar", 330),

        ("Pune", "Nashik", 210),
        ("Pune", "Kolhapur", 235),
        ("Pune", "Solapur", 250),
        ("Pune", "Chhatrapati Sambhajinagar", 235),

        ("Nashik", "Chhatrapati Sambhajinagar", 180),
        ("Nashik", "Jalgaon", 190),

        ("Chhatrapati Sambhajinagar", "Jalgaon", 160),
        ("Chhatrapati Sambhajinagar", "Nanded", 265),

        ("Nagpur", "Amravati", 155),
        ("Nagpur", "Nanded", 340),

        ("Amravati", "Jalgaon", 300),
        ("Amravati", "Chhatrapati Sambhajinagar", 360),
        ("Jalgaon", "Nanded", 370),

        ("Kolhapur", "Solapur", 235),
    ]

    for u, v, w in edges:
        g.add_edge(u, v, w, directed=False)

# ---------- Menu ----------
def menu():
    print("\n=== Shortest Route Finder (Dijkstra) ===")
    print("1. Add node")
    print("2. Delete node")
    print("3. Add edge")
    print("4. Delete edge")
    print("5. Show graph")
    print("6. Shortest path (Dijkstra)")
    print("7. Load sample graph")
    print("0. Exit")

def ask(prompt):
    return input(prompt).strip()

def ask_weight():
    while True:
        try:
            w = float(ask("Enter non-negative weight: "))
            if w < 0:
                print("Weight must be non-negative.")
                continue
            return w
        except ValueError:
            print("Invalid number. Try again.")

def main():
    g = Graph()
    while True:
        menu()
        choice = ask("Choose an option: ")

        if choice == "1":
            n = ask("New node: ")
            print("Added." if g.add_node(n) else "Failed (exists/invalid).")

        elif choice == "2":
            n = ask("Node to delete: ")
            print("Deleted." if g.delete_node(n) else "Not found.")

        elif choice == "3":
            u = ask("From node: ")
            v = ask("To node: ")
            w = ask_weight()
            directed = (ask("Directed edge? (y/n) [y]: ").lower() or "y") == "y"
            print("Added." if g.add_edge(u, v, w, directed) else "Failed (check nodes).")

        elif choice == "4":
            u = ask("From node: ")
            v = ask("To node: ")
            directed = (ask("Directed edge? (y/n) [y]: ").lower() or "y") == "y"
            print("Removed." if g.delete_edge(u, v, directed) else "No such edge/nodes.")

        elif choice == "5":
            g.show()

        elif choice == "6":
            if not g.adj:
                print("Graph is empty.")
                continue
            src = ask("Source: ")
            dst = ask("Destination: ")
            try:
                dist, prev = g.dijkstra(src, dst)
                if dist.get(dst, float('inf')) == float('inf'):
                    print(f"No path from {src} to {dst}.")
                    continue
                p = g.path(prev, src, dst)
                print("Shortest path:", " -> ".join(p))
                print(f"Total distance: {dist[dst]} km")
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == "7":
            g = Graph()
            load_sample_graph(g)
            print("Loaded Maharashtra 10-city graph.")

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
