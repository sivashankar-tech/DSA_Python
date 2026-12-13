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


    def inorderTraversal(self)->int:
        sumobj=0
        current=self.root
        stack=[]
        while(current is not None or stack):
            if(current is not None):
                # //Visit the node first
                stack.append(current)
                # //Remember the current node
                current = current.left
            else:
                #Return to Previous Node
                node=stack.pop()
                #Procees it
                print(node.value)
                sumobj=sumobj+node.value
                # Explore its right subtree
                current=node.right
        return sumobj

if __name__=="__main__":
    tree = Tree()
    tree.addElement(50)
    tree.addElement(40)
    tree.addElement(20)
    tree.addElement(45)

    sumobj= tree.inorderTraversal()
    print("SUM :: ",sumobj)
