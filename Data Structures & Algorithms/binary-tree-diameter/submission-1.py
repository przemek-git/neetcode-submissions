# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:        
        maxLength = 0
        def dfs(node):
            if not node:
                return 0
            
            nonlocal maxLength

            maxLeft = dfs(node.left)
            maxRight = dfs(node.right)
            maxLength = max((maxLeft + maxRight), maxLength)
            
            return max(maxLeft, maxRight) + 1

        dfs(root)

        return maxLength