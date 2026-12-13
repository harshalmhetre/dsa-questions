# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        inMap = {}  # to store the index of the element and element 
        for ind , ele in enumerate(inorder):
            inMap[ele] = ind 
        
    
        def tree(preStart , instart , inend ):  # start of the preorder gives us root node so paartitioning the left and right fromm root in inorder 

            if  instart > inend :
                return None
            ele= preorder[preStart]  # getting root 
            ind = inMap[ele]  # getting index of root in the inorder

            root = TreeNode(ele) # making root 
            leftsize = ind-instart # to get pointer at rigth nodes starting index 
            root.left = tree(preStart + 1, instart , ind- 1) # making left subtree in smimlar way 
            root.right = tree(preStart + leftsize + 1 , ind+ 1 , inend) # making right subtree in similar way 

            return root 

        

        return tree( 0 , 0 , len(inorder)-1  ) # calling the function .  


