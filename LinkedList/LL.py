class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

#Insert at beginning
    def insert_begin(self,data):
        newNode = Node(data)
        newNode.next = self.head
        self.head = newNode

#Insert at end
    def insert_end(self,data):
        newNode = Node(data)
        if self.head is None:
            self.head=newNode
            return
        temp = self.head
        while temp.next is not None:
            temp = temp.next
        temp.next = newNode

#Insert at specific position
    def insert_pos(self,data,pos):
        newNode = Node(data)

        if pos == 1:
            newNode.next = self.head
            self.head = newNode
            return
        for i in range(1, pos-1):
            if temp is None:
                print("Invalid Position")
                return
            temp = temp.next #traversal
        if temp is None:
            print("Invalid Position")
            return

        newNode.next = temp.next
        temp.next = newNode     

#Delete from beginning
    def del_beginning(self):
        if self.head is None:
            print("List is empty")
            return
        self.head = self.head.next       

    