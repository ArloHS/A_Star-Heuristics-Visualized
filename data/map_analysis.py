import matplotlib.pyplot as plt
import numpy as np

# Put in data manually (i know...)
data = {
    "Low": {
        "Dijkstra's": {"Time": 0.0000386, "Nodes": 6},
        "A* (Euclidean)": {"Time": 0.0000312, "Nodes": 6},
        "A* (Manhattan)": {"Time": 0.0000370, "Nodes": 6}
    },
    "Medium": {
        "Dijkstra's": {"Time": 0.0000286, "Nodes": 14},
        "A* (Euclidean)": {"Time": 0.0000486, "Nodes": 15},
        "A* (Manhattan)": {"Time": 0.0000248, "Nodes": 8}
    },
    "High": {
        "Dijkstra's": {"Time": 0.0000396, "Nodes": 26},
        "A* (Euclidean)": {"Time": 0.0000682, "Nodes": 26},
        "A* (Manhattan)": {"Time": 0.0000565, "Nodes": 23}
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
plt.xlabel("Map Complexity")
plt.ylabel("Time (seconds)")
plt.title("Time Taken per Algorithm by Map Complexity")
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
plt.xlabel("Map Complexity")
plt.ylabel("Nodes Visited")
plt.title("Nodes Visited per Algorithm by Map Complexity")
plt.xticks(x, mazes)
plt.legend()
plt.yscale("log")
plt.tight_layout()
plt.show()