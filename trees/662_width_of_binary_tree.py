# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def widthOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        q = deque([(root, 0)])
        ans = 0

        while q:

            first_index = q[0][1]  # check the index/col no of first element the level
            last_index = q[-1][1]  # check the index/col no last element in level

            ans = max(ans, last_index - first_index + 1)  # formula for the width of binary tree  Width= Last Index - First Index+ 1

            for i in range(len(q)):

                node, index = q.popleft()

                if node.left:
                    q.append((node.left, 2 * index + 1))

                if node.right:
                    q.append((node.right, 2 * index + 2))

        return ans
