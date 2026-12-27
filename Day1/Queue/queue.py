class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

#Insert elements at rear
    def enqueue(self,data):
        newNode = Node(data)

        #If queue is empty
        if self.rear is None:
            self.front = newNode
            self.rear = newNode
        else:
            self.rear.next = newNode
            self.rear = newNode
            print(data,"inserted in queue")

#Delete element
    def dequeue(self):
        if self.rear is None:
            print("Queue is empty")
        else:
            removed = self.front.data
            self.front = self.front.next

            #if queue becomes empty
            if self.front is None:
                self.rear = None
            print(removed, "Removed from the queue")

    def peek(self):
        if self.front is None:
            print("Queue is empty")
        else:
            print("Front element: ", self.front.data)

#Display queue
    def display(self):
        if self.front is None:
            print("Queue is empty")
            return
        temp = self.front

        while temp is not None:
            print(temp.data, end = "->")
            temp = temp.next
        print("None")

#creating object
q = Queue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

q.display()

q.dequeue()

q.display()

q.peek()