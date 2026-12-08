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
            self.root=Node(value)
            return
        current=self.root
        while True:
            if value<current.value:
                if current.left is None:
                    current.left=Node(value)
                    return
                current=current.left
                
            elif value>current.value:
                if current.right is None:
                    current.right = Node(value)
                    return
                current=current.right
            else:
                return


    def preOrderTraversal(self)->int:

        current=self.root
        stack=[]
        while(current is not None or stack):
            if(current is not None):
                print(current.value)
                stack.append(current)
                current = current.left
            else:
                node=stack.pop()
                current=node.right


if __name__=="__main__":
    tree = Tree()
    tree.addElement(50)
    tree.addElement(40)
    tree.addElement(30)
    tree.addElement(35)
    tree.addElement(10)
    tree.preOrderTraversal()


