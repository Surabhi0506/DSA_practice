class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
        self.prev = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None

    #insert at beginning
    def insert_begin(self,data):
        newNode = Node(data)

        if self.head is None:
            self.head = newNode
        else:
            newNode.next = self.head
            self.head.prev = newNode
            self.head = newNode

    def insert_end(self,data):
        newNode = Node(data)

        if self.head is None:
            self.head = newNode
            
            return
        temp = self.head

        while temp.next is not None:
            temp = temp.next 

        temp.next = newNode
        newNode.prev = temp

#display in forward direction
    def display_forward(self):
        temp = self.head

        while temp is not None:
            print(temp.data, end = "<->")
            temp = temp.next

        print("None")

#display in backward direction
    def display_backward(self):
        temp = self.head

        if temp is None:
            print("List is empty")
            return
        #Move to last node
        while temp.next is not None:
            temp = temp.next

        #Traverse backwards
        while temp is not None:
            print(temp.data, end = "<->")
            temp = temp.prev
        print("None")

#Delete a node
    def delete(self,key):
        temp = self.head

        while temp is not None:
            if temp.data == key:
                #if first node
                if temp.prev is None:
                    self.head = temp.next
                else:
                    temp.prev.next = temp.next

                #if not last node
                if temp.next is not None:
                    temp.next.prev = temp.prev
                print("Key deleted")
                return
            temp = temp.next
            print("Key not found")

#Creating object
dll = DoublyLinkedList()

dll.insert_end(10)
dll.insert_end(20)
dll.insert_end(30)

print("Forward:")
dll.display_forward()

print("Backward:")
dll.display_backward()

# Insert at beginning
dll.insert_begin(5)

print("After inserting 5:")
dll.display_forward()

# Delete element
dll.delete(20)

print("After deleting 20:")
dll.display_forward()