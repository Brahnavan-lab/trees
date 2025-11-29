class Node:
    #constructor
    def __init__(self,n):
        self.value =n
        self.left= None
        self.right = None

root = Node(15) 
root.left = Node(11)
root.right = Node(4)
root.left.left = Node(13)
root.left.right = Node(5)
root.right.left = Node(89)
root.right.right = Node(100)

def pre_order_traversal(root):
    print(root.value)
    if root.left != None:
        pre_order_traversal(root.left)
    if root.right != None:
        pre_order_traversal(root.right)

def post_order_traversal(root):
    if root.left != None:
        post_order_traversal(root.left)
    if root.right != None:
        post_order_traversal(root.right)
    print(root.value)

def in_order_traversal(root):
    if root.left != None:
        in_order_traversal(root.left)
    print(root.value)
    if root.right != None:
        in_order_traversal(root.right)

#pre_order_traversal(root)
#post_order_traversal(root)
in_order_traversal(root)