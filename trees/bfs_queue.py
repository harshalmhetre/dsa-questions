from collections import deque # To use the queue for FIFO operations 
# Tree structures 
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# Level Order_traversal 
def bfs_traversal(root):
    if not root:
        return []
    
    result = []  # To store the nodes values
    queue = deque([root])
    
    while queue: # Till the queue is not empty 
        node = queue.popleft() # take out first element from queue .
        result.append(node.val) # add the node taken out from the queue to result array 
        
        if node.left:  # add left of current node to queue.
            queue.append(node.left)
        if node.right: # add right of current node to queue.
            queue.append(node.right)
            
    return result
