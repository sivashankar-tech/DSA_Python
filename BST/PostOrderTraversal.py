class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class Tree:
    def __init__(self):
        self.root = None

    def addElement(self, value):
        if self.root is None:
            self.root = Node(value)
            return
        current = self.root
        while True:
            if value < current.value:
                if current.left is None:
                    current.left = Node(value)
                    return
                current = current.left
            elif value > current.value:
                if current.right is None:
                    current.right = Node(value)
                    return
                current = current.right
            else:
                return




    def postOrderTraversal(self) -> None:
        # current = the node we are moving toward right now.
        # We start at the root of the tree.
        current = self.root

        # stack = nodes we have passed on the way down and still must come back to.
        # A tree node cannot go back to its parent, so the stack remembers the path.
        stack = []

        # last_visited = the most recent node we PRINTED.
        # It tells us whether we are returning from a node's right subtree.
        last_visited = None

        # Keep going while there is a node to move to (current)
        # OR there are still nodes waiting on the stack.
        # We stop only when both are empty: nowhere to go and nothing to come back to.
        while current is not None or stack:

            # ---------- Situation A: current is a real node ----------
            if current is not None:
                # Remember this node, because we must come back to it later
                # (after its left and right subtrees are finished).
                stack.append(current)

                # Move to the left child. If it is None, the next pass
                # will fall into Situation B.
                current = current.left

            # ---------- Situation B: current is None (dead end) ----------
            else:
                # Look at the node on top of the stack WITHOUT removing it.
                # This is the node whose left side we just finished.
                top = stack[-1]

                # Two conditions must BOTH be true to go right:
                #   1. top.right is not None  -> a right child exists
                #   2. last_visited is not top.right  -> we did NOT just come back
                #      from that right child, so it has not been processed yet
                if top.right is not None and last_visited is not top.right:
                    # Right subtree still pending: move into it.
                    # top stays on the stack, because we will return to it again.
                    current = top.right

                else:
                    # Either there is no right child, or we already finished it.
                    # Left and right are both done, so now it is this node's turn.
                    print(top.value)

                    # Remove it from the stack (we are finished with it)
                    # and record it as the last node printed.
                    # current stays None, so the next pass looks at the new top.
                    last_visited = stack.pop()


if __name__ == "__main__":
    tree = Tree()
    tree.addElement(50)
    tree.addElement(40)
    tree.addElement(30)
    tree.addElement(35)
    tree.addElement(10)
    tree.postOrderTraversal()