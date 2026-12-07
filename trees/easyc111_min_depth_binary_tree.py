class Solution:
    # recusrive code using DFS
    def minDepth(self, root: Optional[TreeNode]) -> int:

        # Base case: Empty tree
        if not root:
            return 0

        # If left child is missing,
        # we must go through the right subtree
        if not root.left:
            return 1 + self.minDepth(root.right)

        # If right child is missing,
        # we must go through the left subtree
        if not root.right:
            return 1 + self.minDepth(root.left)

        # If both children exist,
        # calculate the minimum depth of both subtrees
        left = self.minDepth(root.left)
        right = self.minDepth(root.right)

        return 1 + min(left, right)

  # Non recursive code using BFS 
  def minDepth(self, root: Optional[TreeNode]) -> int:

        # Base case: Empty tree
        if not root:
            return 0

        # If left child is missing,
        # we must go through the right subtree
        if not root.left:
            return 1 + self.minDepth(root.right)

        # If right child is missing,
        # we must go through the left subtree
        if not root.right:
            return 1 + self.minDepth(root.left)

        # If both children exist,
        # calculate the minimum depth of both subtrees
        left = self.minDepth(root.left)
        right = self.minDepth(root.right)

        return 1 + min(left, right)
