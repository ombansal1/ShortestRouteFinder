Here’s a **clean, professional README.md** you can use directly for your GitHub repository:

---

# 🗺️ Shortest Route Finder (Dijkstra’s Algorithm)

A **Python-based interactive console app** to create, visualize, and compute **shortest routes between cities or nodes** using **Dijkstra’s algorithm**.
Built for simplicity and clarity — great for students, learners, and quick experimentation.

---

## 🚀 Features

* ➕ Add / Delete nodes
* 🔗 Add / Delete edges (directed or undirected)
* 🧮 Compute shortest path using **Dijkstra’s algorithm**
* 📊 View the current graph as an adjacency list
* 🏙️ Load a sample **Maharashtra 10-city** road network
* 🧠 Minimal, well-structured, and easy to extend

---

## 🧭 Sample Graph 

The sample dataset includes:

```
Mumbai, Pune, Nashik, Chhatrapati Sambhajinagar, Jalgaon,
Nagpur, Amravati, Kolhapur, Solapur, Nanded
```

With realistic road distances (in km) connecting them.
Example edges:

```
Mumbai — Pune (150)
Mumbai — Nashik (170)
Pune — Kolhapur (235)
Nagpur — Amravati (155)
...
```

---

## ⚙️ Installation & Usage

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/ombansal1/ShortestRouteFinder.git
cd ShortestRouteFinder
```

### 2️⃣ Run the App

```bash
python3 main.py
```

You’ll see a menu like:

```
=== Shortest Route Finder (Dijkstra) ===
1. Add node
2. Delete node
3. Add edge
4. Delete edge
5. Show graph
6. Shortest path (Dijkstra)
7. Load sample graph (Maharashtra 10-city)
0. Exit
```

---

## 🧩 Example Run

```
=== Shortest Route Finder (Dijkstra) ===
Choose an option: 7
Loaded Maharashtra 10-city graph.

Choose an option: 6
Source: Mumbai
Destination: Nanded

Shortest path: Mumbai -> Chhatrapati Sambhajinagar -> Nanded
Total distance: 595.0 km
```

---

## 🧠 How It Works

* Uses **Dijkstra’s algorithm** implemented with a **min-heap (priority queue)** from Python’s `heapq` module.
* Keeps the graph in an **adjacency list** for efficient lookups.
* Supports both **directed** and **undirected** edges.

---

## 🧱 File Structure

```
shortest-route-finder/
│
├── main.py   # Main script
└── README.md                  # Project documentation

```

---

## 🧑‍💻 Tech Stack

* **Language:** Python 3
* **Algorithm:** Dijkstra’s shortest path
* **Libraries:** Standard Python (`heapq`, `input`, `print`)

---

## 🧩 Future Enhancements (Ideas 💡)

* 🌐 Export routes to a map visualization (e.g., via `folium` or Google Maps API)
* 🗂️ Import graph from CSV or JSON
* 🧮 Add algorithms: A*, Bellman–Ford, or Floyd–Warshall
* 🖥️ GUI version with Tkinter or Streamlit

---

## 💬 Author

**Om Bansal**
📧 [[ombansal2109@gmail.com](mailto:ombansal2109@gmail.com)]
🐙 [GitHub Profile](https://github.com/ombansal1)

---
