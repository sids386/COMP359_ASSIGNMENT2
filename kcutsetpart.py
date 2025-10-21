from itertools import combinations
from copy import deepcopy
from bfs import bfs  

def is_connected(graph):
    """Check if the graph is connected using existing bfs()."""
    if not graph.nodes:
        return True
    start_node = next(iter(graph.nodes))
    traversal = bfs(graph, start_node)
    # If BFS visited all nodes, it's connected
    return len(traversal) == len(graph.nodes)


def k_cutset(graph, k):
    """Return True and the cutset if removing k nodes disconnects the graph."""
    nodes = list(graph.nodes.keys())
    for subset in combinations(nodes, k):
        temp_graph = deepcopy(graph)
        for node in subset:
            temp_graph.remove_node(node)
        if not is_connected(temp_graph):
            print(f"Removing nodes {subset} disconnects the graph.")
            return True, subset
    print(f"No {k}-cutset found.")
    return False, None
