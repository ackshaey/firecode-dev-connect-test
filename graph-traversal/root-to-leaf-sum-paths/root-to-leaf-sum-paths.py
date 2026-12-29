# Root-to-Leaf Sum Paths (Graph traversal, Medium)
# https://firecode.io/problems/py/root-to-leaf-sum-paths?ref=gh

from typing import List, Optional
from TreeNode import TreeNode

class Solution:
    def path_sum(self, root: Optional[TreeNode], target_sum: int) -> List[List[int]]:
        result = []
        path = []
        def dfs(node, remaining):
            if node is None:
                return
            path.append(node.data)
            remaining -= node.data
            if node.left is None and node.right is None and remaining == 0:
                result.append(path[:])
            dfs(node.left, remaining)
            dfs(node.right, remaining)
            path.pop()
        dfs(root, target_sum)
        return result
