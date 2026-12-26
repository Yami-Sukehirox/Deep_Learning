import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(9, 6))

input_nodes = [1, 2, 3]
hidden_nodes = [0.5, 1.5, 2.5, 3.5]
output_nodes = [2]

input_x = 1
hidden_x = 4
output_x = 7

for i in input_nodes:
    for j in hidden_nodes:
        ax.plot([input_x, hidden_x], [i, j], color="gray", alpha=0.5)

for i in hidden_nodes:
    ax.plot([hidden_x, output_x], [i, output_nodes[0]], color="gray", alpha=0.5)

for i, y in enumerate(input_nodes):
    ax.scatter(input_x, y, s=800, color="skyblue", edgecolors="black")
    ax.text(input_x, y, f"X{i+1}", ha="center", va="center")

for i, y in enumerate(hidden_nodes):
    ax.scatter(hidden_x, y, s=800, color="orange", edgecolors="black")
    ax.text(hidden_x, y, f"N{i+1}", ha="center", va="center")

ax.scatter(output_x, output_nodes[0], s=800, color="lightgreen", edgecolors="black")
ax.text(output_x, output_nodes[0], "O1", ha="center", va="center")

ax.text(input_x, 4.3, "INPUT LAYER", ha="center")
ax.text(hidden_x, 4.3, "HIDDEN LAYER", ha="center")
ax.text(output_x, 4.3, "OUTPUT LAYER", ha="center")

ax.set_title("Artificial Neural Network")
ax.set_xlim(0, 8)
ax.set_ylim(0, 5)
ax.axis("off")

plt.show()
