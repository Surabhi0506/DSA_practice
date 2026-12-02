class Node:
    def __init__(self, pid,pname,priority):
        self.pid = pid
        self.pname = pname
        self.priority = priority
        self.next = None

class PriorityQueue:
    def __init__(self):
        self.front = None

    def enqueue(self,pid,pname,priority):
        newNode = Node(pid,pname,priority)

        if self.front is None or priority < self.front.priority:
            newNode.next = self.front
            self.front = newNode
        else:
            temp = self.front

            while temp.next is not None and temp.next.priority <= priority:
                temp = temp.next

            newNode.next = temp.next
            temp.next = newNode
        print(pname, "added to queue")

    def display_next(self):
        if self.front is None:
            print("Queue is empty")
        else:
            print("Next patient to be treated: ")
            print("Patient_ID: ", self.front.pid)
            print("Patient Name: ", self.front.pname)
            print("Priority: ", self.front.priority)

    def dequeue(self):
        if self.front is None:
            print("Queue is empty")
        else:
            removed = self.front
            self.front = self.front.next

            print(removed.pname, "treated and removed from the queue")

    def display(self):
        if self.front is None:
            print("Queue is empty")
            return
        temp = self.front

        print("Patients in priority order: ")
        while temp is not None:
            print("Patient ID:", temp.pid)
            print("Patient Name:", temp.pname)
            print("Priority:", temp.priority)
            print("--------------------")

            temp = temp.next


# Creating object
q = PriorityQueue()

# Adding patients
q.enqueue(101, "Rahul", 2)
q.enqueue(102, "Priya", 1)
q.enqueue(103, "Amit", 3)
q.enqueue(104, "Neha", 2)

# Display all patients
q.display()

# Display next patient
q.display_next()

# Remove patient after treatment
q.dequeue()

# Display remaining patients
q.display()
