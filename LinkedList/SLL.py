class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None
#to insert node at the beginning    
    def insert_begin(self,data):
        new_node = Node(data) #initializes new node
        new_node.next = self.head #new_node points to head

        self.head = new_node #head points to new_node

#to insert node at the end
    def insert_end(self,data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node #insert new_node as head if its empty
            return

        temp = self.head
        while temp.next is not None:
            temp = temp.next 

        temp.next = new_node

#to delete a specific node
    def delete(self,data):
        if self.head is None:
            return

        if self.head == data:
            self.head = self.head.next #if head is the key to be deleted then head.next points to the next node deleting the first node which was head.
            return
        temp = self.head

        while temp.next is not None:
            if temp.next.data == data:
                temp.next = temp.next.next #points to the next of the next node deleting the middle node
                return
            temp = temp.next

#to search a specific node
    def search(self,data):
        temp = self.head #temp points to the head node so that head pointer is not lost 

        while temp is not None:
            if temp.data == data: #checks for the node data if it matches the key
                return True
            temp = temp.next
        return False

    def display(self):
        temp = self.head

        while temp is not None:
            print(temp.data, end = "=>")
            temp = temp.next
        print("None")

#to print the reverse of the list
    def reverse(self):
        prev = None
        current = self.head

        while current is not None:
            nxt = current.next
            current.next = prev
            prev = current
            current = nxt
        self.head = prev

ll = LinkedList()
ll.insert_end(10)
ll.insert_end(20)
ll.insert_end(30)
ll.insert_begin(5)
ll.display()

ll.delete(10)
ll.display()
print(ll.search(20))



        
