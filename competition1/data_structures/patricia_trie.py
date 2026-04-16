class PatriciaNode:
    def __init__(self, value=None):
        self.value = value  # Store value at the node
        self.left = None  # Left child
        self.right = None  # Right child
        self.edge = None  # The string stored on the edge to this node

class PatriciaTrie:
    def __init__(self):
        self.root = PatriciaNode()  # Root node with no value

    def _get_bit(self, char, bit_pos):
        """Get bit at position bit_pos (0 or 1) from character char."""
        return (ord(char) >> bit_pos) & 1

    def _common_prefix_length(self, s1, s2):
        """Returns the length of the common prefix (in bits) between two strings."""
        common_length = 0
        for c1, c2 in zip(s1, s2):
            if c1 == c2:
                common_length += 8  # Characters are the same, 8 bits match
            else:
                for i in range(8):  # Check bit by bit if characters differ
                    if self._get_bit(c1, 7 - i) == self._get_bit(c2, 7 - i):
                        common_length += 1
                    else:
                        return common_length
        return common_length

    def _split_edge(self, parent, node, prefix_len):
        """Split the edge of a node at the given bit position."""
        # Create a new node at the split point
        new_node = PatriciaNode()
        new_node.edge = node.edge[:prefix_len // 8]  # The common prefix in bytes
        remaining_bits = prefix_len % 8
        if remaining_bits:
            # Keep part of the next byte for further splitting
            new_node.edge += chr(ord(node.edge[prefix_len // 8]) >> (8 - remaining_bits))

        # Update the current node's edge to represent the remaining edge after split
        node.edge = node.edge[prefix_len // 8:]
        if remaining_bits:
            node.edge = chr(ord(node.edge[0]) & (255 >> remaining_bits)) + node.edge[1:]

        # Attach the node as the child of the new node
        if self._get_bit(node.edge[0], 7):
            new_node.right = node
        else:
            new_node.left = node

        # Attach the new node to the parent
        if parent is None:  # Handle case when we're splitting at the root
            self.root = new_node
        else:
            if parent.left == node:
                parent.left = new_node
            else:
                parent.right = new_node

    def insert(self, key, value):
        """Inserts a key-value pair into the Patricia trie."""
        node = self.root
        parent = None
        direction = None

        while node:
            if not node.edge:
                break

            common_prefix_len = self._common_prefix_length(key, node.edge)
            if common_prefix_len == len(node.edge) * 8:
                key = key[len(node.edge):]  # Move down to the next level
                parent = node
                if self._get_bit(key[0], 7):
                    node = node.right
                    direction = "right"
                else:
                    node = node.left
                    direction = "left"
            else:
                # Split the edge at the common prefix
                self._split_edge(parent, node, common_prefix_len)
                break

        # Create a new leaf node
        new_node = PatriciaNode(value)
        new_node.edge = key  # Store remaining key on the edge

        # Attach the new node to the parent
        if parent is None:  # Handle root case
            if self._get_bit(key[0], 7):
                self.root.right = new_node
            else:
                self.root.left = new_node
        else:
            if direction == "right":
                parent.right = new_node
            else:
                parent.left = new_node

    def search(self, key):
        """Search for the value associated with the key."""
        node = self.root

        while node:
            if not node.edge:
                return node.value

            common_prefix_len = self._common_prefix_length(key, node.edge)
            if common_prefix_len == len(node.edge) * 8:
                key = key[len(node.edge):]
                if self._get_bit(key[0], 7):
                    node = node.right
                else:
                    node = node.left
            else:
                return None  # No match found

        return None
