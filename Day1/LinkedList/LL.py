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

        temp = self.head
        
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

#Delete
    def delete(self,key):
        temp = self.head

#if list is empty
        if temp is None:
            print("List is empty")
            return

#if first node needs to be deleted
        if temp.data == key:
            self.head = temp.next
            print("Key is deleted")
            return

#find the node before the key
        while temp.next is not None:
            if temp.next.data == key:
                temp.next = temp.next.next
                print("Key is deleted")
                return
            temp = temp.next
        print(key, "not found")

#display linkedlist
    def display(self):
        temp = self.head

        while temp is not None:
            print(temp.data, end = "->")
            temp = temp.next
        print("None")

#search linkedlist
    def search(self,key):
        temp = self.head

        while temp is not None:
            if temp.data == key:
                print(key, "found")
                return
            
            temp = temp.next
        print(key, "not found")

#creating object
ll = LinkedList()

# Inserting elements
ll.insert_end(10)
ll.insert_end(20)
ll.insert_end(30)

print("Linked List:")
ll.display()

# Insert at beginning
ll.insert_begin(5)

print("After inserting 5:")
ll.display()

# Search
ll.search(20)

# Delete
ll.delete(20)

print("After deleting 20:")
ll.display()


              

    