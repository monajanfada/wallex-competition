import networkx as nx
import matplotlib.pyplot as plt
from data_structures.patricia_trie import *

class PatriciaTrieViz:
    def __init__(self, trie):
        self.trie = trie
        self.root = trie.root

    def _add_edges(self, graph, node:PatriciaNode, parent=None, edge_label=None):
        """Helper function to recursively add edges to the graph."""
        if node is None:
            return

        # Create a more descriptive label for the node
        node_label = f"Value: {node.value}\nKey:{node.edge}"

        graph.add_node(node_label)

        if parent is not None:
            # If there's a parent, create an edge from parent to current node
            graph.add_edge(parent, node_label, label=edge_label)

        # Recur for left and right children
        if node.left:
            self._add_edges(graph, node.left, node_label, '0')
        if node.right:
            self._add_edges(graph, node.right, node_label, '1')

    def _hierarchical_pos(self, G, root=None, width=1., vert_gap=0.2, vert_loc=0, xcenter=0.5):
        """Create a hierarchical layout for a networkx graph."""
        pos = self._hierarchical_recur(G, root, width, vert_gap, vert_loc, xcenter)
        return pos

    def _hierarchical_recur(self, G, root, width=1., vert_gap=0.2, vert_loc=0, xcenter=0.5, pos=None, parent=None, visited=None):
        """Recursively assign positions to nodes for hierarchical layout."""
        if pos is None:
            pos = {}
        if visited is None:
            visited = set()

        if root is None:
            root = list(G.nodes)[0]

        # Avoid revisiting nodes
        if root in visited:
            return pos
        visited.add(root)

        # Assign position to current node
        pos[root] = (xcenter, vert_loc)

        # Get children nodes, excluding the parent node to avoid infinite recursion
        children = list(G.neighbors(root))
        if parent is not None:
            children = [child for child in children if child != parent]  # Exclude parent to avoid cycles

        # If there are children, calculate the positions recursively
        if len(children) > 0:
            dx = width / len(children)
            nextx = xcenter - width / 2 - dx / 2
            for child in children:
                nextx += dx
                pos = self._hierarchical_recur(G, child, width=dx, vert_gap=vert_gap, vert_loc=vert_loc - vert_gap, 
                                               xcenter=nextx, pos=pos, parent=root, visited=visited)
        return pos

    def draw(self):
        """Draw the Patricia Trie in a hierarchical layout using networkx and matplotlib."""
        if self.root is None:
            print("Trie is empty.")
            return

        # Create a graph object using networkx
        graph = nx.DiGraph()

        # Recursively add edges to the graph
        self._add_edges(graph, self.root)

        # Get the hierarchical position of nodes
        pos = self._hierarchical_pos(graph)

        # Draw the graph
        nx.draw(graph, pos, with_labels=True, node_size=3000, node_color="lightblue", font_size=10, font_weight="bold", arrows=False)

        # Draw edge labels (0 and 1 for left and right edges)
        edge_labels = nx.get_edge_attributes(graph, 'label')
        nx.draw_networkx_edge_labels(graph, pos, edge_labels=edge_labels)

        # Show the graph
        plt.show()
