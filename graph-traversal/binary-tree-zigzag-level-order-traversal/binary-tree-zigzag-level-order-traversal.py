# Binary Tree Zigzag Level Order Traversal (Graph traversal, Medium)
# https://firecode.io/problems/py/binary-tree-zigzag-level-order-traversal?ref=gh

from typing import List, Optional
from collections import deque
from TreeNode import TreeNode

class Solution:
    def zigzag_level_order(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []
        result = []
        queue = deque([root])
        left_to_right = True
        while queue:
            level = []
            for _ in range(len(queue)):
                node = queue.popleft()
                level.append(node.data)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            if not left_to_right:
                level.reverse()
            result.append(level)
            left_to_right = not left_to_right
        return result
