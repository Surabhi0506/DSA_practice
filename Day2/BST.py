class Node:
    def __init__(self,value):
        self.left = None
        self.data = value
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, new_node):
        if self.root is None:
            self.root = new_node
        else:
            temp = self.root
            while True:
                if new_node.data < temp.data: #left subtree
                    if temp.left is None:
                        temp.left = new_node
                        return
                    else:
                        temp = temp.left #traversal
                else:                    #right subtree
                    if temp.right is None: 
                        temp.right = new_node
                        return
                    else:
                        temp = temp.right

    def inorder(self,rt):
        if rt is None:
            return
        else:
            self.inorder(rt.left)
            print(rt.data, end = " ")
            self.inorder(rt.right)

    def preorder(self,rt):
        if rt is None:
            return
        else:
            print(rt.data, end = " ")
            self.preorder(rt.left)
            self.preorder(rt.right)

    def postorder(self,rt):
        if rt is None:
            return
        else:
            self.postorder(rt.left)
            self.postorder(rt.right)
            print(rt.data, end = " ")

    def findminmax(self):
        temp = self.root
        while temp.left is not None:
            temp = temp.left
        print("\nMinimum value: ", temp.data)

        while temp.right is not None:
            temp = temp.right
        print("\nMaximum values: ", temp.data)

b = BST()
b.insert(Node(100))
b.insert(Node(50))
b.insert(Node(34))
b.insert(Node(78))
b.insert(Node(3))
b.insert(Node(19))

print("\nInorder: ")
b.inorder(b.root)

print("\nPreorder: ")
b.preorder(b.root)

print("\nPostorder: ")
b.postorder(b.root)

b.findminmax()