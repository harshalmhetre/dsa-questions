Time	O(n)	Every node is visited exactly once.
Space	O(n) worst case	Queue can contain up to O(n) nodes.

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        
        res = [] 
        q = deque()
        q.append(root)

        while q :
            rightSide = None   # Initialize to None if there is no node in the level give None.
            qLen = len(q)
            for i in range(qLen):
                node = q.popleft()
                if node :
                    rightSide = node # for each new element in the level change he rightside element at last element right side will point.
                    q.append(node.left )
                    q.append(node.right)
            
            if rightSide : # check if there is rightside node present or not.
                res.append(rightSide.val) # append the value of the node in res.
            
        return res 
