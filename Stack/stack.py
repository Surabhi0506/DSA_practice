class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.top = None

    def push(self,data):
        newNode = Node(data)

        newNode.next = self.top
        self.top = newNode

        print(data, "inserted into stack")

    def pop(self):
        if self.top is None:
            print("Stack is empty")
        else:
            removed = self.top.data
            self.top = self.top.next

            print(removed, "removed from the stack")

    def peek(self):
        if self.top is None:
            print("Stack is empty")
        else:
            ("Top element: ", self.top.data)

    def search(self,key):
        temp = self.top

        while temp is not None:
            if temp.data == key:
                print("Data found: ", key)
                return
            temp = temp.next
        print("Data found")
        
#display stack
    def display(self):
        if self.top is None:
            print("Stack is empty")
            return
        temp = self.top

        print("Stack elements")
        while temp is not None:
            print(temp.data)
            temp = temp.next
        print()
#creating object
s = Stack()

s.push(10)
s.push(20)
s.push(30)

s.display()

s.pop()
s.display()

s.peek()