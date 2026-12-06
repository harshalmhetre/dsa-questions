# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    # inorder transversal of the tree modified to get leaf nodes in array and return same array .
    def inOrder(self , root , s ):

        if root is None :
            return 
        
        if root.left is None and root.right is None : # Adds leaf nodes of the tree to the list , and returns that lists .
            s.append(root.val)
        
        self.inOrder(root.left , s)
        self.inOrder(root.right , s)

    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        
        s1 = [] # Initailize the array of leaf elements for tree 1
        s2 = [] # Initailize the array of leaf elements for tree 2

        self.inOrder(root1,s1)
        self.inOrder(root2,s2)

        return s1 == s2 # check whether the leaf nodes are same in both trees.


        
