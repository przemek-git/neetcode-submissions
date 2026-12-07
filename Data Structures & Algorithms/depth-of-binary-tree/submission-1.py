# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:

        def dfs(node, depth):
            if not node:
                return depth
            
            depth += 1

            leftDepth = dfs(node.left, depth)
            rightDepth = dfs(node.right, depth)

            return max(leftDepth, rightDepth) 

        biggest = dfs(root, 0)

        return biggest 
        

