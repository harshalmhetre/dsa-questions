# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    # Recursive Function to get the max height 
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root == None :
            return 0
        # call for left tree
        leftDepth = self.maxDepth(root.left)
        # call for the right tree
        rightDepth = self.maxDepth(root.right)
        # +1 because current root nodes level should be added to the maximum of subtrees heights 
        return 1+ max(leftDepth , rightDepth)

  
    # Non recurcise function for same above 
    def maxDepth(self, root: Optional[TreeNode]) -> int:
          
          # Use dfs for the traversal and giv the depth to each node accordingly 
          stack = [[root, 1]]
          res = 0 
  
          while stack :
              node , depth= stack.pop()
  
              if node :
                  # using the max of the depth and res values 
                  res = max (res , depth )
                  # to calculate the values of the left nodes height 
                  stack.append([node.left , depth + 1  ])
                  # to calculate the height of the right tree. 
                  stack.append([node.right , depth + 1 ])
  
          return res 

    
    
