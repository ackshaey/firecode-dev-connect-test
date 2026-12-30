# Count Superior Nodes in Binary Tree (Graph traversal, Easy)
# https://firecode.io/problems/py/count-superior-nodes-in-binary-tree?ref=gh

from TreeNode import TreeNode

class Solution:
    def good_nodes(self, root: TreeNode) -> int:
        def dfs(node, largest):
            if node is None:
                return 0
            good = 0
            if node.data >= largest:
                good = 1
                largest = node.data
            return good + dfs(node.left, largest) + dfs(node.right, largest)
        return dfs(root, root.data)
