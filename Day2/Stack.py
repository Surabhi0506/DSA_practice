class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.top = None
        
    def push(self,data):
        new_node = Node(data)

        new_node.next = self.top
        self.top = new_node

        print(data, "inserted into stack")

    def pop(self):
        if self.top is None:
            print("Stack is empty")
        else:
            removed = self.top.data
            self.top = self.top.next

            print(removed, "removed from stack")

    def peek(self):
        if self.top is None:
            print("Stack is empty")
        else:
            print("Top element: ", self.top.data)

    def display(self):
        if self.top is None:
            print("Stack is empty")
            return
        
        temp = self.top
        print("Stack elements: ")
        while temp is not None:
            print(temp.data)
            temp = temp.next

s = Stack()
s.push(10)
s.push(20)
s.push(30)
s.push(40)

s.display()

s.pop()
s.display()

s.peek()