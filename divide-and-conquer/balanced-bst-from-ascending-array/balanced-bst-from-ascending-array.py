# Balanced BST from Ascending Array (Divide and conquer, Easy)
# https://firecode.io/problems/py/balanced-bst-from-ascending-array?ref=gh

from typing import List, Optional
from TreeNode import TreeNode

class Solution:
    def sorted_array_to_bst(self, nums: List[int]) -> Optional[TreeNode]:
        def build(left, right):
            if left > right:
                return None
            mid = (left + right) // 2
            node = TreeNode(nums[mid])
            node.left = build(left, mid - 1)
            node.right = build(mid + 1, right)
            return node
        return build(0, len(nums) - 1)
