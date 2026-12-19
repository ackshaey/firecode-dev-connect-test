# Height of a binary tree (Recursion, Easy)
# https://firecode.io/problems/py/height-of-a-binary-tree?ref=gh

from TreeNode import TreeNode

class Solution:
    def get_height(self, root: TreeNode) -> int:
        if root is None:
            return 0
        left = self.get_height(root.left)
        right = self.get_height(root.right)
        return 1 + max(left, right)
