
#Worst case O(n2) time complexity as index of each element to find . 
def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        
        if not inorder or not postorder:
            return None
        
        root_val = postorder[-1]
        root = TreeNode(root_val)
        
        mid = inorder.index(root_val)
        
        root.left = self.buildTree(inorder[:mid], postorder[:mid])
        root.right = self.buildTree(inorder[mid + 1 :], postorder[mid : -1])
        
        return root

# Optimal Approach in O(n) using map instead of the index function ton reduce the time complexity 
def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        inMap = {}  # sotre the element and index in inorder 
        for ind , ele in enumerate(inorder):
            inMap[ele] = ind 

        def tree(postEnd , inStart , inEnd ): # function to make the tree 
            if inStart > inEnd : # check whether the tree can be made or not 
                return None
            
            root_val = postorder[postEnd] # as last element in the post ordere is root so make it root 
            root = TreeNode(root_val)
            
            mid = inMap[root_val] # get index in the inorder of the root and split in left and right tree 
            right_size = inEnd - mid +1  # get right size as in postorder the left subtree root will be at left of root by rightsize 
            root.left = tree(postEnd - right_size ,inStart , mid -1 ) # call for the left subtree
            root.right = tree(postEnd -1 , mid + 1 , inEnd) # call for the right subtree . 
          
            return root
        
        return tree(len(postorder) -1  , 0 , len(inorder) - 1)
