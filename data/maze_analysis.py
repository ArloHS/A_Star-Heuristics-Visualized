import matplotlib.pyplot as plt
import numpy as np

# # Put in data manually (i know...)
data = {
    "Low": {
        "Dijkstra's": {"Time": 0.0006, "Nodes": 164},
        "A* (Euclidean)": {"Time": 0.0003, "Nodes": 60},
        "A* (Manhattan)": {"Time": 0.0002, "Nodes": 45}
    },
    "Medium": {
        "Dijkstra's": {"Time": 0.0045, "Nodes": 552},
        "A* (Euclidean)": {"Time": 0.0014, "Nodes": 286},
        "A* (Manhattan)": {"Time": 0.0009, "Nodes": 186}
    },
    "High": {
        "Dijkstra's": {"Time": 0.0203, "Nodes": 3250},
        "A* (Euclidean)": {"Time": 0.0012, "Nodes": 232},
        "A* (Manhattan)": {"Time": 0.0008, "Nodes": 232}
    }
}

mazes = list(data.keys())
algorithms = list(data["Low"].keys())
times = {alg: [data[maze][alg]["Time"] for maze in mazes] for alg in algorithms}
nodes = {alg: [data[maze][alg]["Nodes"] for maze in mazes] for alg in algorithms}

# Plotting
plt.figure(figsize=(10, 5))
x = np.arange(len(mazes))
width = 0.25
plt.bar(x - width, [times["Dijkstra's"][i] for i in range(len(mazes))], width, label="Dijkstra's", color="red")
plt.bar(x, [times["A* (Euclidean)"][i] for i in range(len(mazes))], width, label="A* (Euclidean)", color="green")
plt.bar(x + width, [times["A* (Manhattan)"][i] for i in range(len(mazes))], width, label="A* (Manhattan)", color="blue")
plt.xlabel("Maze Complexity")
plt.ylabel("Time (seconds)")
plt.title("Time Taken per Algorithm by Maze Complexity")
plt.xticks(x, mazes)
plt.legend()
plt.yscale("log")
plt.tight_layout()
plt.show()

# Plotting
plt.figure(figsize=(10, 5))
plt.bar(x - width, [nodes["Dijkstra's"][i] for i in range(len(mazes))], width, label="Dijkstra's", color="red")
plt.bar(x, [nodes["A* (Euclidean)"][i] for i in range(len(mazes))], width, label="A* (Euclidean)", color="green")
plt.bar(x + width, [nodes["A* (Manhattan)"][i] for i in range(len(mazes))], width, label="A* (Manhattan)", color="blue")
plt.xlabel("Maze Complexity")
plt.ylabel("Nodes Visited")
plt.title("Nodes Visited per Algorithm by Maze Complexity")
plt.xticks(x, mazes)
plt.legend()
plt.yscale("log")
plt.tight_layout()
plt.show()