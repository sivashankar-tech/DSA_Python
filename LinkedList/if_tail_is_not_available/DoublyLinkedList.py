class Node:
    def __init__(self,value:int=0):
        self.value=value
        self.next:Node|None = None
        self.prev:Node|None = None

class DoublyLinkedList:

    def __init__(self):
        self.head: Node | None = None
        self.tail: Node | None = None

    def insert_at_first(self, value):
        current = Node(value)
        current.next = self.head
        current.prev = None

        if self.head is not None:  # empty list: new node is also the tail
            self.head.prev = current
        self.head = current

    def display(self):
        current = self.head
        while current is not None:
            print(current.value)
            last=current
            current = current.next

        while last is not None:
            print(last.value," --> ",end="")
            last = last.prev
        print("End")


if __name__ == '__main__':
    list = DoublyLinkedList()
    list.insert_at_first(3)
    list.insert_at_first(5)
    list.insert_at_first(7)
    list.display()