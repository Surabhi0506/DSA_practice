class Node:
    def __init__(self,pid,pname,quantity,price):
        self.pid = pid
        self.pname = pname
        self.quantity = quantity
        self.price = price
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

#Add products at the end
    def add_products(self,pid,pname,quantity,price):
        newNode = Node(pid,pname,quantity,price)

        if self.head is None:
            self.head = newNode
            return
        temp = self.head
        while temp.next is not None:
            temp = temp.next
        temp.next = newNode

#Search product
    def search(self,pid):
        temp = self.head

        while temp is not None:
            if temp.pid == pid:
                print("Product Found!")
                print(temp.pid,temp.pname,temp.quantity,temp.price)
                return
            temp = temp.next
        print("Product not found")

#update quantity
    def update(self,pid,quantity):
        temp = self.head

        while temp is not None:
            if temp.pid == pid:
                temp.quantity = quantity
                print("Quantity updated.")
                return
            temp = temp.next
        print("Product not found")

#Delete product
    def delete(self,pid):
        if self.head is None: #if list is empty no deletion
            print("List is empty")
            return

        if self.head.pid == pid: #if productid is the head node
            self.head = self.head.next
            print("Product deleted")
            return

        temp = self.head
        while temp.next is not None: #traverse to the node before the pid
            if temp.next.pid == pid:
                temp.next = temp.next.next
                print("Product Deleted")
                return
            temp = temp.next
        print("Product not found")

#Display all products
    def display(self):
        temp = self.head

        if temp is None:
            print("List is empty")
            return

        while temp is not None:
            print(temp.pid, temp.pname,temp.quantity, temp.price)
            temp = temp.next

#find highest priced product
    def highest_price(self):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head
        highest = temp

        while temp is not None:
            if temp.price > highest.price:
                highest = temp

            temp = temp.next

        print("Highest priced product: ")
        print(highest.pid, highest.pname, highest.quantity, highest.price)

#Display products below stock limit
    def low_stock(self,limit):
        temp = self.head
        found = False

        while temp is not None:
            if temp.quantity < limit:
                print(temp.pid, temp.pname, temp.quantity, temp.price)
                found = True

            temp = temp.next

        if not found:
            print("No products below limit")

#Main program
ll = LinkedList()

while True:
    print("\n-----Supermarket Management-------")
    print("1. Add Product: ")
    print("2. Search Product: ")
    print("3. Update Quantity: ")
    print("4. Delete ")
    print("5. Display Products")
    print("6. Highest Price")
    print("7. Low Stock")
    print("8. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        pid = int(input("Enter Product ID: "))
        name = input("Enter Product Name: ")
        quantity = int(input("Enter Quantity: "))
        price = float(input("Enter Price: "))

        ll.add_products(pid, name, quantity, price)
        ll.display()
        
    elif ch == 2:
        pid = int(input("Enter Product ID: "))
        ll.search(pid)

    elif ch == 3:
        pid = int(input("Enter Product ID: "))
        quantity = int(input("Enter new quantity: "))
        ll.update(pid, quantity)

    elif ch == 4:
        pid = int(input("Enter Product ID: "))
        ll.delete(pid)

    elif ch == 5:
        ll.display()

    elif ch == 6:
        ll.highest_price()

    elif ch == 7:
        limit = int(input("Enter quantity limit: "))
        ll.low_stock(limit)

    elif ch == 8:
        break

    else:
        print("Invalid choice")
