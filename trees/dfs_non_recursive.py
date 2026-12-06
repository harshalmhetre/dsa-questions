# DFS Inorder Traversal using stack 

def inorder(root):
    stack = []
    curr = root

    while curr or stack:

        # Go to the leftmost node
        while curr:
            stack.append(curr)
            curr = curr.left

        # Process the node
        curr = stack.pop()
        print(curr.val, end=" ")

        # Visit right subtree
        curr = curr.right

# Preirder DFS Transversal  
def preorder(root):
    if root is None:
        return

    stack = [root]  # store the root at start

    while stack:
        curr = stack.pop()
        print(curr.val, end=" ")

        if curr.right:
            stack.append(curr.right)  # we need to traverse down to left first and we are using stak so we push right first.

        if curr.left: # left will stay at the top so as we can use it later. 
            stack.append(curr.left)


# PostOrder tree traversal 

def postorder(root):
    if root is None:
        return

    stack1 = [root]  # First collect nodes in root-right-left order, then reverse the order using the second stack.
    stack2 = []

    while stack1:
        curr = stack1.pop()
        stack2.append(curr)

        if curr.left:  # as we are doing reverse of the preorder putting the data in stack from left first so it can be traversed back correctly. 
            stack1.append(curr.left)

        if curr.right:
            stack1.append(curr.right)
  # Reverse the Root -> Right -> Left order to get Left -> Right -> Root by traversing the stack2 and poping out elements .
    while stack2:
        print(stack2.pop().val, end=" ")
