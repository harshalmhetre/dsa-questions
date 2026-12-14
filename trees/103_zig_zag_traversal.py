# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        res = []       # Implementing the BFS just keeping the flag for alternating the level.
        q = deque([root])
        flag = False  # IF false then reverse the order and if true as it is append to the res.
        while q :
            level = []

            for node in range(len(q)):
                node  = q.popleft()

                level.append(node.val)

                if node.left :
                    q.append(node.left)
                if node.right :
                    q.append(node.right)
            
            if flag :  # Check flag is if reverse or not .
                level.reverse()   
            
            res.append(level)

            flag = not flag  # alter the flag value for each level.
        return res
