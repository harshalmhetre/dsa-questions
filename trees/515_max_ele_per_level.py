BFS traversal	O(n)	
Finding maximum	O(n) 
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def largestValues(self, root: TreeNode | None) -> list[int]:
        
        res = []
        if not root :
            return res
        q = deque()
        q.append(root)

        while q :

            lev_max = float('-inf')
            qLen = len(q)

            for i in range(qLen):
                node = q.popleft()
                lev_max = max(node.val , lev_max)   # check max element before the appending the left and right 
                if node.left:  # check whether the node left is null 
                    q.append(node.left)

                if node.right:  # check whether the node right is null
                    q.append(node.right)
                    
            res.append(lev_max)

        return res 
