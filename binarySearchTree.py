class Node:
    def __init__(self,value):
        self.value=value
        self.left=None
        self.right=None

class Tree:
    def __init__(self):
        self.root=None

    def addElement(self,value):
        if self.root is None:
            self.root= Node(value)
            return
        current = self.root
        while True:
            if value<current.value:
                if current.left is None:
                    current.left=Node(value)
                    return
                current=current.left
                
            elif value>current.value:
                if current.right is None:
                    current.right=Node(value)
                    return
                current=current.right
            else:
                return
        
        
def inorder(node, out):
    if node:
        inorder(node.left, out)
        out.append(node.value)
        inorder(node.right, out)
    return out


def main():
    tree = Tree()
    for v in [50, 30, 70, 20, 40, 60, 80, 30, 50]:  # includes duplicates
        tree.addElement(v)
    result = inorder(tree.root, [])
    print("Inorder:", result)
    assert result == [20, 30, 40, 50, 60, 70, 80], "BST is wrong"
    assert tree.root.value == 50
    assert tree.root.left.value == 30 and tree.root.right.value == 70
    print("All checks passed")


if __name__ == "__main__":
    main()
