from graph import Graph
from test_graph import build_test_graph
import networkx as nx
import matplotlib.pyplot as plt

def visualize(graph, title):
    G = nx.Graph()
    for node, neighbors in graph.nodes.items():
        for neighbor in neighbors:
            G.add_edge(node, neighbor)
    nx.draw(G, with_labels=True, node_color='skyblue', node_size=800)
    plt.title(title)
    plt.show()


if __name__ == "__main__":
    g = build_test_graph()
    visualize(g, "Original Connected Graph")

    result, cut_nodes = k_cutset(g, 3)
    if result:
        # visualize after removing those nodes
        for n in cut_nodes:
            g.remove_node(n)
        visualize(g, f"Graph After Removing Nodes {cut_nodes}")
