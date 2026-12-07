# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        def dfs(node, biggest):
            if not node:
                return 0

            good = 1 if node.val >= biggest else 0

            biggest = max(biggest, node.val)

            left = dfs(node.left, biggest)
            right = dfs(node.right, biggest)

            return good + left + right
        
        total = dfs(root, float('-inf'))

        return total