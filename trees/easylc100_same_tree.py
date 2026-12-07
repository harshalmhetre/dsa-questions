class Solution:
    def isSameTree(self, p, q):

        # Case 1: Both nodes are None
        # This means both trees have the same structure at this position.
        if not p and not q:
            return True

        # Case 2: Only one node is None
        # This means the tree structures are different.
        if not p or not q:
            return False

        # Case 3: Both nodes exist, but their values are different.
        if p.val != q.val:
            return False

        # Case 4: Compare the left subtrees.
        left = self.isSameTree(p.left, q.left)

        # Compare the right subtrees.
        right = self.isSameTree(p.right, q.right)

        # Both left and right subtrees must be identical.
        return left and right
