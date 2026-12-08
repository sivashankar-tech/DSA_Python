class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

def arrToLinkedList(arr):
    size=len(arr)
    if size==0:
        return None
    head=Node(arr[0])
    current=head
    
    
    for i in range(1,size):
        current.next=Node(arr[i])
        current=current.next
    
    return head

def printLinkedList(head):
    current=head
    while current is not None:
        print(f"{current.data} -> ",end="")
        current=current.next
    print("None")
    
if __name__=="__main__":
    arr=[1,2,3,4,5]
    head=arrToLinkedList(arr)
    printLinkedList(head)