class Node:
    def __init__(self,data:int):
        self.data=data
        self.next=None

class LinkedList:
    def __init__(self):
        self.head=None
        self.tail=None
        self.size:int=0


    def insert_at_first(self, data):
        node=Node(data)
        node.next=self.head
        self.head=node
        if self.tail is None:
            self.tail=self.head
        self.size+=1
    def insert_at_last(self,data):
        if self.tail is None:
            self.insert_at_first(data)
            return

        node=Node(data)
        self.tail.next=node
        self.tail=node
        self.size+=1

    def insert(self, idx:int, value:int):
        if idx==0:
            self.insert_at_first(value)
            return
        if idx==self.size-1:
            self.insert_at_last(value)
            return

        current=self.head
        for i in range(1, idx):
            current=current.next
        node=Node(value)
        node.next=current.next
        current.next=node
        self.size+=1

    def display(self):
        current:Node=self.head
        while current is not None:
            print(f"{current.data} --> ",end="")
            current=current.next
        print("END")
        print("Size is ",self.size)

if __name__ == '__main__':
    linkedlist=LinkedList()
    linkedlist.insert_at_first(3)
    linkedlist.insert_at_first(5)
    linkedlist.insert_at_first(7)
    linkedlist.insert_at_last(100)
    linkedlist.insert(2,6)

    linkedlist.display()



