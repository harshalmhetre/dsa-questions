class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:

        # Function to check whether two subtrees are mirror images
        def isMirror(left, right):

            # Both nodes are None, so they are symmetric
            if not left and not right:
                return True

            # Only one node is None, so they are not symmetric
            if not left or not right:
                return False

            # Check values and compare opposite children
            return (
                left.val == right.val
                and isMirror(left.left, right.right)
                and isMirror(left.right, right.left)
            )

        return isMirror(root.left, root.right)
