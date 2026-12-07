# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:

        # use binary search algorithm two seperate from the left right tree 
        # add nodes to the left as well as right 
        def helper( l , r ) :
            if l > r :
                return None 
            
            m = (l+ r) // 2 
            # add middle node to the root then call same function for the left and right
            root = TreeNode(nums[m])
            # get left tree 
            root.left = helper(l , m - 1)
            # get right tree
            root.right = helper(m +1 , r)
            
            # return root after calculating each nodes .
            return root 
        return helper(0 , len(nums) - 1)

        

        
